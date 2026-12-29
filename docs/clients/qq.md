# QQ

`QQOAuth20` 使用 QQ 互联网站应用的授权码流程。

## 配置应用

1. 登录 [QQ 互联](https://connect.qq.com/)，完成开发者认证。
2. 创建网站应用，填写站点资料和授权回调地址，申请 QQ 登录及 `get_user_info` 权限。
3. 完成验证和审核后，在应用详情中记录 APP ID 和 APP KEY。

## 登录与读取资料

```python
from fastapi_oauth20 import FastAPIOAuth20, QQOAuth20

client = QQOAuth20(client_id="APP ID", client_secret="APP KEY")
redirect_uri = "https://example.com/auth/qq/callback"
callback = FastAPIOAuth20(client, redirect_uri=redirect_uri)


async def login_url(state: str) -> str:
    return await client.get_authorization_url(redirect_uri, state=state)


async def read_user(token: dict) -> dict:
    return await client.get_userinfo(token["access_token"], openid=token.get("openid"))
```

按[完整示例](../usage.md)绑定回调，并在兑换授权码前校验 `state`。客户端会在兑换授权码时请求同时返回 `openid`。如果令牌响应没有这个字段，`get_userinfo()` 会先查询 OpenID 并核对应用 ID。返回的用户资料包含 `openid`。

`refresh_token` 只能使用一次。调用 `await client.refresh_token(token["refresh_token"])` 后，请保存新令牌。服务端日志应隐藏请求 URL 中的密钥和令牌。

参阅[授权与续期](https://wiki.connect.qq.com/使用authorization_code获取access_token/)、[获取 OpenID](https://wiki.connect.qq.com/获取用户openid_oauth2-0/) 和[读取用户资料](https://wiki.connect.qq.com/get_user_info)。
