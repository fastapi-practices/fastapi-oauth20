from fastapi_oauth20.clients._weixin import WeChatOAuth20Base


class WeChatOpenOAuth20(WeChatOAuth20Base):
    """WeChat Open Platform QR login for websites."""

    def __init__(self, client_id: str, client_secret: str):
        super().__init__(
            client_id,
            client_secret,
            authorize_endpoint='https://open.weixin.qq.com/connect/qrconnect',
            scope='snsapi_login',
        )

    def _authorization_params(self, redirect_uri: str) -> dict[str, str]:
        return {**super()._authorization_params(redirect_uri), 'lang': 'cn'}
