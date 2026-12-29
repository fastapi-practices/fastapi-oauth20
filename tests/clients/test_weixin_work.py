import asyncio

from urllib.parse import parse_qs, urlsplit

import httpx
import pytest
import respx

from fastapi_oauth20 import WeChatWorkOAuth20
from fastapi_oauth20.errors import AccessTokenError, GetUserInfoError


@pytest.mark.asyncio
@respx.mock
async def test_wecom_logins_share_only_the_application_credential():
    client = WeChatWorkOAuth20('corp', 'secret', agent_id=123)
    redirect_uri = 'https://example.org/cb?x=1&y=2'
    url = urlsplit(await client.get_authorization_url(redirect_uri, state='state'))
    assert (url.netloc, url.path) == ('login.work.weixin.qq.com', '/wwlogin/sso/login')
    assert parse_qs(url.query) == {
        'login_type': ['CorpApp'],
        'appid': ['corp'],
        'agentid': ['123'],
        'redirect_uri': [redirect_uri],
        'state': ['state'],
    }
    application = respx.get('https://qyapi.weixin.qq.com/cgi-bin/gettoken').respond(
        json={'errcode': 0, 'access_token': 'app', 'expires_in': 7200}
    )
    identity = respx.get('https://qyapi.weixin.qq.com/cgi-bin/auth/getuserinfo').mock(
        side_effect=lambda request: httpx.Response(200, json={'errcode': 0, 'userid': request.url.params['code']})
    )
    first, second = await asyncio.gather(client.get_access_token('a'), client.get_access_token('b'))
    assert application.call_count == 1
    assert dict(application.calls.last.request.url.params) == {'corpid': 'corp', 'corpsecret': 'secret'}
    assert identity.call_count == 2
    assert identity.calls.last.request.url.params['access_token'] == 'app'
    assert (first['userid'], second['userid']) == ('a', 'b')

    member = respx.get('https://qyapi.weixin.qq.com/cgi-bin/user/get').respond(json={'userid': 'a', 'name': 'Alice'})
    user = await client.get_userinfo(first['access_token'], first['userid'])
    assert user['name'] == 'Alice'
    assert dict(member.calls.last.request.url.params) == {'access_token': 'app', 'userid': 'a'}
    with pytest.raises(GetUserInfoError):
        await client.get_userinfo(second['access_token'], second['userid'])
    identity.respond(json={'errcode': 40029})
    with pytest.raises(AccessTokenError):
        await client.get_access_token('invalid')
