from typing import Any

from fastapi_oauth20.errors import GetUserInfoError, OAuth20RequestError, RefreshTokenError
from fastapi_oauth20.oauth20 import OAuth20Base


class OSChinaOAuth20(OAuth20Base):
    """OSChina OAuth2 client implementation."""

    def __init__(self, client_id: str, client_secret: str):
        """
        Initialize OSChina OAuth2 client.

        :param client_id: OSChina OAuth application client ID.
        :param client_secret: OSChina OAuth application client secret.
        :return:
        """
        super().__init__(
            client_id=client_id,
            client_secret=client_secret,
            authorize_endpoint='https://www.oschina.net/action/oauth2/authorize',
            access_token_endpoint='https://www.oschina.net/action/openapi/token',
            refresh_token_endpoint='https://www.oschina.net/action/openapi/token',
            userinfo_endpoint='https://www.oschina.net/action/openapi/user',
        )

    async def _request_token(
        self, endpoint: str, data: dict[str, str], err_class: type[OAuth20RequestError]
    ) -> dict[str, Any]:
        data['dataType'] = 'json'
        return await super()._request_token(endpoint, data, err_class)

    async def refresh_token(self, refresh_token: str, *, redirect_uri: str | None = None) -> dict[str, Any]:
        if self.refresh_token_endpoint is None:
            raise RefreshTokenError('The refresh token address is missing')
        data = {'grant_type': 'refresh_token', 'refresh_token': refresh_token}
        if redirect_uri:
            data['redirect_uri'] = redirect_uri
        return await self._request_token(self.refresh_token_endpoint, data, RefreshTokenError)

    async def get_userinfo(self, access_token: str) -> dict[str, Any]:
        return await self._request_json(
            'GET', self.userinfo_endpoint, GetUserInfoError, params={'access_token': access_token, 'dataType': 'json'}
        )
