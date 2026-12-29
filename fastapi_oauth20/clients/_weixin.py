from typing import Any

from fastapi_oauth20.errors import AccessTokenError, GetUserInfoError, RefreshTokenError
from fastapi_oauth20.oauth20 import OAuth20Base


class WeChatOAuth20Base(OAuth20Base):
    """Shared SNS flow for official accounts and Open Platform websites."""

    scope_separator = ','
    authorization_fragment = '#wechat_redirect'

    def __init__(self, client_id: str, client_secret: str, *, authorize_endpoint: str, scope: str):
        super().__init__(
            client_id=client_id,
            client_secret=client_secret,
            authorize_endpoint=authorize_endpoint,
            access_token_endpoint='https://api.weixin.qq.com/sns/oauth2/access_token',
            refresh_token_endpoint='https://api.weixin.qq.com/sns/oauth2/refresh_token',
            userinfo_endpoint='https://api.weixin.qq.com/sns/userinfo',
            default_scopes=[scope],
        )

    def _authorization_params(self, redirect_uri: str) -> dict[str, str]:
        return {'appid': self.client_id, 'redirect_uri': redirect_uri, 'response_type': 'code'}

    async def get_access_token(
        self, code: str, redirect_uri: str | None = None, code_verifier: str | None = None
    ) -> dict[str, Any]:
        return await self._request_json(
            'GET',
            self.access_token_endpoint,
            AccessTokenError,
            params={
                'appid': self.client_id,
                'secret': self.client_secret,
                'code': code,
                'grant_type': 'authorization_code',
            },
            headers=self.request_headers,
        )

    async def refresh_token(self, refresh_token: str) -> dict[str, Any]:
        if self.refresh_token_endpoint is None:
            raise RefreshTokenError('The refresh token address is missing')
        return await self._request_json(
            'GET',
            self.refresh_token_endpoint,
            RefreshTokenError,
            params={'appid': self.client_id, 'grant_type': 'refresh_token', 'refresh_token': refresh_token},
            headers=self.request_headers,
        )

    async def get_userinfo(self, access_token: str, openid: str | None = None) -> dict[str, Any]:
        if not openid:
            raise GetUserInfoError('openid is required')
        return await self._request_json(
            'GET',
            self.userinfo_endpoint,
            GetUserInfoError,
            params={'access_token': access_token, 'openid': openid, 'lang': 'zh_CN'},
        )
