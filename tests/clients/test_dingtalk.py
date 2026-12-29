import json

from typing import Annotated
from urllib.parse import parse_qs, urlsplit

import pytest
import respx

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

from fastapi_oauth20 import DingTalkOAuth20, FastAPIOAuth20
from fastapi_oauth20.errors import RefreshTokenError


@pytest.mark.asyncio
@respx.mock
async def test_dingtalk_web_login_and_refresh():
    client = DingTalkOAuth20('ding', 'secret')
    url = urlsplit(
        await client.get_authorization_url('https://example.org/cb', state='state', scope=['openid', 'corpid'])
    )
    assert (url.netloc, url.path) == ('login.dingtalk.com', '/oauth2/auth')
    assert parse_qs(url.query)['scope'] == ['openid+corpid']
    assert parse_qs(url.query)['prompt'] == ['consent']

    tokens = respx.post('https://api.dingtalk.com/v1.0/oauth2/userAccessToken').respond(
        json={'accessToken': 'token', 'refreshToken': 'refresh', 'expireIn': 7200}
    )
    profile = respx.get('https://api.dingtalk.com/v1.0/contact/users/me').respond(json={'openId': 'user'})
    app = FastAPI()

    @app.get('/callback')
    async def callback(result: Annotated[tuple[dict, str | None], Depends(FastAPIOAuth20(client))]):
        token, state = result
        user = await client.get_userinfo(token['access_token'])
        return [user['openId'], state, token['expires_in']]

    response = TestClient(app).get('/callback?authCode=one-time&state=state')
    assert response.json() == ['user', 'state', 7200]
    assert json.loads(tokens.calls.last.request.content) == {
        'clientId': 'ding',
        'clientSecret': 'secret',
        'grantType': 'authorization_code',
        'code': 'one-time',
    }
    assert profile.calls.last.request.headers['x-acs-dingtalk-access-token'] == 'token'
    renewed = await client.refresh_token('old')
    assert renewed['refresh_token'] == renewed['refreshToken'] == 'refresh'
    assert json.loads(tokens.calls.last.request.content) == {
        'clientId': 'ding',
        'clientSecret': 'secret',
        'grantType': 'refresh_token',
        'refreshToken': 'old',
    }
    tokens.respond(json={'code': 'invalidRefreshToken'})
    with pytest.raises(RefreshTokenError):
        await client.refresh_token('expired')
