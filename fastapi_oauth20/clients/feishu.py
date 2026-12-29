from typing import Any

import httpx

from fastapi_oauth20.errors import GetUserInfoError, OAuth20RequestError
from fastapi_oauth20.oauth20 import OAuth20Base


class FeiShuOAuth20(OAuth20Base):
    """FeiShu (Lark) OAuth2 client implementation."""

    def __init__(self, client_id: str, client_secret: str):
        """
        Initialize FeiShu OAuth2 client.

        :param client_id: FeiShu app client ID from the FeiShu developer console.
        :param client_secret: FeiShu app client secret from the FeiShu developer console.
        :return:
        """
        super().__init__(
            client_id=client_id,
            client_secret=client_secret,
            authorize_endpoint='https://accounts.feishu.cn/open-apis/authen/v1/authorize',
            access_token_endpoint='https://accounts.feishu.cn/oauth/v3/token',
            refresh_token_endpoint='https://accounts.feishu.cn/oauth/v3/token',
            userinfo_endpoint='https://open.feishu.cn/open-apis/authen/v1/user_info',
            default_scopes=[
                'contact:user.employee_id:readonly',
                'contact:user.base:readonly',
                'contact:user.email:readonly',
            ],
        )

    @staticmethod
    def get_json_result(response: httpx.Response, *, err_class: type[OAuth20RequestError]) -> dict[str, Any]:
        result = OAuth20Base.get_json_result(response, err_class=err_class)
        if result.get('code', 0) != 0:
            raise err_class('Feishu rejected the request', response)
        if err_class is GetUserInfoError and 'code' in result:
            if not isinstance(result.get('data'), dict):
                raise GetUserInfoError('Missing Feishu user information', response)
            return result['data']
        return result
