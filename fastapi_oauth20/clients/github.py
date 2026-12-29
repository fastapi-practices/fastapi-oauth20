from typing import Any

from fastapi_oauth20.errors import GetUserInfoError
from fastapi_oauth20.oauth20 import OAuth20Base


class GitHubOAuth20(OAuth20Base):
    """GitHub OAuth2 client implementation."""

    def __init__(self, client_id: str, client_secret: str):
        """
        Initialize GitHub OAuth2 client.

        :param client_id: GitHub OAuth App client ID.
        :param client_secret: GitHub OAuth App client secret.
        :return:
        """
        super().__init__(
            client_id=client_id,
            client_secret=client_secret,
            authorize_endpoint='https://github.com/login/oauth/authorize',
            access_token_endpoint='https://github.com/login/oauth/access_token',
            userinfo_endpoint='https://api.github.com/user',
            default_scopes=['user', 'user:email'],
        )

    async def get_userinfo(self, access_token: str) -> dict[str, Any]:
        """
        Retrieve user information from GitHub API.

        :param access_token: Valid GitHub access token with appropriate scopes.
        :return:
        """
        headers = {
            'Authorization': f'Bearer {access_token}',
            'Accept': 'application/vnd.github+json',
            'X-GitHub-Api-Version': '2026-03-10',
        }
        result = await self._request_json('GET', self.userinfo_endpoint, GetUserInfoError, headers=headers)
        if result.get('email') is not None:
            return result

        response = await self._request('GET', f'{self.userinfo_endpoint}/emails', headers=headers)
        try:
            emails = response.json()
        except ValueError as exc:
            raise GetUserInfoError('Result serialization failed.', response) from exc
        if not isinstance(emails, list):
            raise GetUserInfoError('Expected a list of GitHub emails', response)

        addresses = [
            item
            for item in emails
            if isinstance(item, dict) and item.get('email') and item.get('verified') is not False
        ]
        primary = next((item['email'] for item in addresses if item.get('primary')), None)
        result['email'] = primary or (addresses[0]['email'] if addresses else None)
        return result
