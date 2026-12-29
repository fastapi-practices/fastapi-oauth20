from urllib.parse import parse_qs, urlsplit

import pytest
import respx

from fastapi_oauth20 import QQOAuth20
from fastapi_oauth20.errors import AccessTokenError, GetUserInfoError, HTTPXOAuth20Error


@pytest.mark.asyncio
@respx.mock
async def test_qq_openid_and_refresh():
    client = QQOAuth20('123', 'secret')
    redirect_uri = 'https://example.org/cb?a=b&c=d'
    url = urlsplit(await client.get_authorization_url(redirect_uri, 'state', ['get_user_info', 'list_album']))
    assert (url.netloc, url.path) == ('graph.qq.com', '/oauth2.0/authorize')
    assert parse_qs(url.query)['scope'] == ['get_user_info,list_album']
    tokens = respx.get('https://graph.qq.com/oauth2.0/token').respond(
        json={'access_token': 'token', 'openid': 'user', 'refresh_token': 'refresh'}
    )
    profile = respx.get('https://graph.qq.com/user/get_user_info').respond(json={'ret': 0, 'nickname': 'name'})
    token = await client.get_access_token('code', redirect_uri)
    assert dict(tokens.calls.last.request.url.params) == {
        'grant_type': 'authorization_code',
        'client_id': '123',
        'client_secret': 'secret',
        'code': 'code',
        'redirect_uri': redirect_uri,
        'fmt': 'json',
        'need_openid': '1',
    }
    user = await client.get_userinfo(token['access_token'], token['openid'])
    assert user['openid'] == 'user'
    assert dict(profile.calls.last.request.url.params) == {
        'access_token': 'token',
        'oauth_consumer_key': '123',
        'openid': 'user',
    }

    tokens.respond(json={'access_token': 'new'})
    renewed = await client.refresh_token(token['refresh_token'])
    assert tokens.calls.last.request.url.params['grant_type'] == 'refresh_token'
    assert tokens.calls.last.request.url.params['refresh_token'] == 'refresh'
    me = respx.get('https://graph.qq.com/oauth2.0/me').respond(json={'client_id': '123', 'openid': 'user'})
    assert await client.get_userinfo(renewed['access_token']) == user
    assert me.calls.last.request.url.params['fmt'] == 'json'
    me.respond(json={'client_id': 'other', 'openid': 'user'})
    with pytest.raises(GetUserInfoError):
        await client.get_userinfo('new')


@pytest.mark.asyncio
@respx.mock
async def test_qq_rejects_provider_errors_and_sanitizes_http_errors():
    client = QQOAuth20('123', 'secret')
    route = respx.get(client.access_token_endpoint).respond(json={'error': 100, 'error_description': 'bad code'})
    with pytest.raises(AccessTokenError):
        await client.get_access_token('invalid', 'https://example.org')
    route.respond(400)
    with pytest.raises(HTTPXOAuth20Error) as exc:
        await client.get_access_token('invalid', 'https://example.org')
    assert 'secret' not in str(exc.value)
    assert exc.value.response.status_code == 400
    respx.get(client.userinfo_endpoint).respond(json={'ret': -1})
    with pytest.raises(GetUserInfoError):
        await client.get_userinfo('token', 'user')
