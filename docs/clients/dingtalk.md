# 钉钉

`DingTalkOAuth20` 用于网站接入钉钉登录，获取用户本人的访问令牌及资料。

## 配置应用

1. 登录[钉钉开放平台](https://open.dingtalk.com/)，创建应用，保存应用的 Client ID（AppKey）和 Client Secret（AppSecret）。
2. 在“钉钉登录与分享”中配置回调域名，确保与服务端使用的回调地址匹配。
3. 开通读取个人信息所需的权限，设置应用可见范围并发布。手机号、邮箱等字段受权限限制。

## 登录与读取资料

```python
from fastapi_oauth20 import DingTalkOAuth20, FastAPIOAuth20

client = DingTalkOAuth20(client_id="AppKey", client_secret="AppSecret")
redirect_uri = "https://example.com/auth/dingtalk/callback"
callback = FastAPIOAuth20(client, redirect_uri=redirect_uri)


async def login_url(state: str) -> str:
    return await client.get_authorization_url(redirect_uri, state=state)


async def read_user(token: dict) -> dict:
    return await client.get_userinfo(token["access_token"])
```

按[完整示例](../usage.md)绑定回调并校验 `state`。依赖会读取钉钉返回的 `authCode`。手动换取令牌时调用 `await client.get_access_token(code=auth_code)`。

默认请求 `openid`。需要同时获取组织标识时传入 `scope=["openid", "corpid"]`。客户端保留原始响应字段，并提供 `access_token`、`refresh_token` 和 `expires_in` 别名。刷新后保存最新凭证。用户资料中的标识为 `openId`。

参阅[获取登录用户的访问凭证](https://open.dingtalk.com/document/development/obtain-identity-credentials)和[获取用户令牌](https://open.dingtalk.com/document/development/obtain-user-token)。
