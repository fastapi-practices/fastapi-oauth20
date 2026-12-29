from typing import Any

from fastapi_oauth20.errors import AccessTokenError
from fastapi_oauth20.oauth20 import OAuth20Base


class WeChatMiniProgram:
    """Exchange wx.login codes for server-side sessions without an OAuth redirect."""

    session_endpoint = 'https://api.weixin.qq.com/sns/jscode2session'

    def __init__(self, client_id: str, client_secret: str):
        self.client_id = client_id
        self.client_secret = client_secret

    async def code_to_session(self, code: str) -> dict[str, Any]:
        """Keep the returned session_key on the server."""
        response = await OAuth20Base._request(
            'GET',
            self.session_endpoint,
            params={
                'appid': self.client_id,
                'secret': self.client_secret,
                'js_code': code,
                'grant_type': 'authorization_code',
            },
        )
        session = OAuth20Base.get_json_result(response, err_class=AccessTokenError)
        if session.get('errcode') or not session.get('openid') or not session.get('session_key'):
            raise AccessTokenError('WeChat Mini Program login failed', response)
        return session
