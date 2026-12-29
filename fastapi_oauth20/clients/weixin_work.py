import asyncio

from math import ceil
from time import monotonic
from typing import Any

from fastapi_oauth20.errors import AccessTokenError, GetUserInfoError
from fastapi_oauth20.oauth20 import OAuth20Base


class WeChatWorkOAuth20(OAuth20Base):
    """WeCom web login for a self-built corporate application."""

    identity_endpoint = 'https://qyapi.weixin.qq.com/cgi-bin/auth/getuserinfo'

    def __init__(self, client_id: str, client_secret: str, agent_id: str | int):
        """Use the enterprise CorpID, application Secret and AgentID respectively."""
        super().__init__(
            client_id=client_id,
            client_secret=client_secret,
            authorize_endpoint='https://login.work.weixin.qq.com/wwlogin/sso/login',
            access_token_endpoint='https://qyapi.weixin.qq.com/cgi-bin/gettoken',
            userinfo_endpoint='https://qyapi.weixin.qq.com/cgi-bin/user/get',
        )
        self.agent_id = str(agent_id)
        self._token_lock = asyncio.Lock()
        self._app_token = ''
        self._expires_at = 0.0

    def _authorization_params(self, redirect_uri: str) -> dict[str, str]:
        return {
            'login_type': 'CorpApp',
            'appid': self.client_id,
            'agentid': self.agent_id,
            'redirect_uri': redirect_uri,
        }

    async def _get_app_token(self) -> tuple[str, float]:
        # Only the application credential is shared between concurrent logins.
        async with self._token_lock:
            now = monotonic()
            if self._app_token and now < self._expires_at - 60:
                return self._app_token, self._expires_at

            response = await self._request(
                'GET',
                self.access_token_endpoint,
                params={'corpid': self.client_id, 'corpsecret': self.client_secret},
            )
            data = self.get_json_result(response, err_class=AccessTokenError)
            token = data.get('access_token')
            lifetime = data.get('expires_in', 0)
            if data.get('errcode') or not isinstance(token, str) or not token or not isinstance(lifetime, int):
                raise AccessTokenError('Invalid WeCom application credential', response)
            self._expires_at = now + lifetime
            self._app_token = token
            return token, self._expires_at

    async def get_access_token(
        self, code: str, redirect_uri: str | None = None, code_verifier: str | None = None
    ) -> dict[str, Any]:
        """Validate the one-time code and return the member identity with the application token."""
        token, expires_at = await self._get_app_token()
        response = await self._request('GET', self.identity_endpoint, params={'access_token': token, 'code': code})
        identity = self.get_json_result(response, err_class=AccessTokenError)
        if identity.get('errcode') in (40014, 42001) and self._app_token == token:
            self._app_token = ''
        if identity.get('errcode') or not isinstance(identity.get('userid'), str) or not identity['userid']:
            raise AccessTokenError('WeCom did not authenticate a corporate member', response)
        return {**identity, 'access_token': token, 'expires_in': max(0, ceil(expires_at - monotonic()))}

    async def get_userinfo(self, access_token: str, userid: str | None = None) -> dict[str, Any]:
        """Read the member identified by the userid returned during code exchange."""
        if not userid:
            raise GetUserInfoError('userid is required')

        response = await self._request(
            'GET', self.userinfo_endpoint, params={'access_token': access_token, 'userid': userid}
        )
        member = self.get_json_result(response, err_class=GetUserInfoError)
        if member.get('errcode') or member.get('userid') != userid:
            raise GetUserInfoError('Failed to retrieve the authenticated WeCom member', response)
        return member
