import pytest
import respx

from fastapi_oauth20 import WeChatMiniProgram
from fastapi_oauth20.errors import AccessTokenError


@pytest.mark.asyncio
@respx.mock
async def test_mini_program_session_exchange():
    client = WeChatMiniProgram('app', 'secret')
    route = respx.get('https://api.weixin.qq.com/sns/jscode2session').respond(
        json={'openid': 'user', 'session_key': 'private'}
    )
    assert (await client.code_to_session('code'))['openid'] == 'user'
    assert dict(route.calls.last.request.url.params) == {
        'appid': 'app',
        'secret': 'secret',
        'js_code': 'code',
        'grant_type': 'authorization_code',
    }
    route.respond(json={'errcode': 40029})
    with pytest.raises(AccessTokenError):
        await client.code_to_session('invalid')
