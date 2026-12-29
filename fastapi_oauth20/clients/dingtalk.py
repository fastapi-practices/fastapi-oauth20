from typing import Any

from fastapi_oauth20.errors import AccessTokenError, GetUserInfoError, OAuth20RequestError, RefreshTokenError
from fastapi_oauth20.oauth20 import OAuth20Base


class DingTalkOAuth20(OAuth20Base):
    """DingTalk web sign-in using a personal access token."""

    authorization_code_parameter = 'authCode'
    scope_separator = '+'

    def __init__(self, client_id: str, client_secret: str):
        super().__init__(
            client_id=client_id,
            client_secret=client_secret,
            authorize_endpoint='https://login.dingtalk.com/oauth2/auth',
            access_token_endpoint='https://api.dingtalk.com/v1.0/oauth2/userAccessToken',
            refresh_token_endpoint='https://api.dingtalk.com/v1.0/oauth2/userAccessToken',
            userinfo_endpoint='https://api.dingtalk.com/v1.0/contact/users/me',
            default_scopes=['openid'],
        )

    def _authorization_params(self, redirect_uri: str) -> dict[str, str]:
        return {**super()._authorization_params(redirect_uri), 'prompt': 'consent'}

    async def get_access_token(
        self, code: str, redirect_uri: str | None = None, code_verifier: str | None = None
    ) -> dict[str, Any]:
        return await self._request_token(
            self.access_token_endpoint, {'grantType': 'authorization_code', 'code': code}, AccessTokenError
        )

    async def refresh_token(self, refresh_token: str) -> dict[str, Any]:
        if self.refresh_token_endpoint is None:
            raise RefreshTokenError('The refresh token address is missing')
        return await self._request_token(
            self.refresh_token_endpoint,
            {'grantType': 'refresh_token', 'refreshToken': refresh_token},
            RefreshTokenError,
        )

    async def _request_token(
        self, endpoint: str, data: dict[str, str], err_class: type[OAuth20RequestError]
    ) -> dict[str, Any]:
        data.update(clientId=self.client_id, clientSecret=self.client_secret)
        token = await self._request_json('POST', endpoint, err_class, required='accessToken', json=data)
        token['access_token'] = token['accessToken']
        if 'refreshToken' in token:
            token['refresh_token'] = token['refreshToken']
        if 'expireIn' in token:
            token['expires_in'] = token['expireIn']
        return token

    async def get_userinfo(self, access_token: str) -> dict[str, Any]:
        return await self._request_json(
            'GET',
            self.userinfo_endpoint,
            GetUserInfoError,
            required='openId',
            headers={'x-acs-dingtalk-access-token': access_token},
        )
