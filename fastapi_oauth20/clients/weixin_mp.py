from fastapi_oauth20.clients._weixin import WeChatOAuth20Base


class WeChatMpOAuth20(WeChatOAuth20Base):
    """WeChat official account web authorization inside WeChat."""

    def __init__(self, client_id: str, client_secret: str):
        super().__init__(
            client_id,
            client_secret,
            authorize_endpoint='https://open.weixin.qq.com/connect/oauth2/authorize',
            scope='snsapi_userinfo',
        )
