from typing import Any

from fastapi_oauth20.errors import GetUserInfoError, OAuth20RequestError
from fastapi_oauth20.oauth20 import OAuth20Base


class QQOAuth20(OAuth20Base):
    """QQ Connect for websites."""

    scope_separator = ','
    openid_endpoint = 'https://graph.qq.com/oauth2.0/me'

    def __init__(self, client_id: str, client_secret: str):
        super().__init__(
            client_id=client_id,
            client_secret=client_secret,
            authorize_endpoint='https://graph.qq.com/oauth2.0/authorize',
            access_token_endpoint='https://graph.qq.com/oauth2.0/token',
            refresh_token_endpoint='https://graph.qq.com/oauth2.0/token',
            userinfo_endpoint='https://graph.qq.com/user/get_user_info',
            default_scopes=['get_user_info'],
        )

    async def _request_token(
        self, endpoint: str, data: dict[str, str], err_class: type[OAuth20RequestError]
    ) -> dict[str, Any]:
        data.update(client_id=self.client_id, client_secret=self.client_secret, fmt='json')
        if data['grant_type'] == 'authorization_code':
            data['need_openid'] = '1'
        return await self._request_json('GET', endpoint, err_class, required='access_token', params=data)

    async def get_openid(self, access_token: str) -> str:
        """Resolve an OpenID when the token response did not include it."""
        data = await self._request_json(
            'GET',
            self.openid_endpoint,
            GetUserInfoError,
            required='openid',
            params={'access_token': access_token, 'fmt': 'json'},
        )
        if str(data.get('client_id')) != self.client_id:
            raise GetUserInfoError('QQ token belongs to a different application')
        return data['openid']

    async def get_userinfo(self, access_token: str, openid: str | None = None) -> dict[str, Any]:
        openid = openid or await self.get_openid(access_token)
        response = await self._request(
            'GET',
            self.userinfo_endpoint,
            params={'access_token': access_token, 'oauth_consumer_key': self.client_id, 'openid': openid},
        )
        profile = self.get_json_result(response, err_class=GetUserInfoError)
        if profile.get('ret') != 0:
            raise GetUserInfoError('QQ user info request failed', response)
        profile['openid'] = openid
        return profile
