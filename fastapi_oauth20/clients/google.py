from typing import Any

from fastapi_oauth20.errors import RevokeTokenError
from fastapi_oauth20.oauth20 import OAuth20Base


class GoogleOAuth20(OAuth20Base):
    """Google OAuth2 client implementation."""

    def __init__(self, client_id: str, client_secret: str):
        """
        Initialize Google OAuth2 client.

        :param client_id: Google OAuth 2.0 client ID from Google Cloud Console.
        :param client_secret: Google OAuth 2.0 client secret from Google Cloud Console.
        :return:
        """
        super().__init__(
            client_id=client_id,
            client_secret=client_secret,
            authorize_endpoint='https://accounts.google.com/o/oauth2/v2/auth',
            access_token_endpoint='https://oauth2.googleapis.com/token',
            refresh_token_endpoint='https://oauth2.googleapis.com/token',
            revoke_token_endpoint='https://oauth2.googleapis.com/revoke',
            userinfo_endpoint='https://openidconnect.googleapis.com/v1/userinfo',
            default_scopes=['email', 'openid', 'profile'],
        )

    async def get_userinfo(self, access_token: str) -> dict[str, Any]:
        profile = await super().get_userinfo(access_token)
        # Keep the v1 field names available to existing callers.
        if 'sub' in profile:
            profile.setdefault('id', profile['sub'])
        if 'email_verified' in profile:
            profile.setdefault('verified_email', profile['email_verified'])
        return profile

    async def revoke_token(self, token: str, token_type_hint: str | None = None) -> None:
        if self.revoke_token_endpoint is None:
            raise RevokeTokenError('The revoke token address is missing')
        await self._request('POST', self.revoke_token_endpoint, data={'token': token})
