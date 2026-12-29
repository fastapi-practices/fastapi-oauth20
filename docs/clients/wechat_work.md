# 企业微信二维码登录

`WeChatWorkOAuth20` 支持企业自建应用的 Web 登录（`CorpApp`），适合让企业成员扫码进入内部系统。

## 配置应用

1. 登录[企业微信管理后台](https://work.weixin.qq.com/)，在“我的企业”中记录企业 ID（CorpID）。
2. 在“应用管理”创建自建应用，设置可见范围并记录 AgentID 和 Secret。
3. 启用网页登录，按平台要求验证回调域名并配置可信 IP。如需读取成员资料，请确认应用对该成员有查看权限。

## 登录与读取成员

```python
from fastapi_oauth20 import FastAPIOAuth20, WeChatWorkOAuth20

client = WeChatWorkOAuth20(client_id="CorpID", client_secret="Secret", agent_id=1000001)
redirect_uri = "https://example.com/auth/wecom/callback"
callback = FastAPIOAuth20(client, redirect_uri=redirect_uri)


async def login_url(state: str) -> str:
    return await client.get_authorization_url(redirect_uri, state=state, lang="zh")


async def read_member(token: dict) -> dict:
    return await client.get_userinfo(token["access_token"], userid=token["userid"])
```

按[完整示例](../usage.md)校验 `state`。回调依赖使用应用凭证和一次性 `code` 取得成员身份，拒绝没有 `userid` 的登录。只需识别用户时，直接使用回调结果中的 `userid` 即可。

`access_token` 是企业应用凭证，同一客户端实例会按有效期缓存它。只在服务端使用，切勿作为成员的登录令牌返回浏览器。成员资料受应用可见范围及字段权限限制。

参阅[构造登录链接](https://developer.work.weixin.qq.com/document/path/98152)、[获取访问用户身份](https://developer.work.weixin.qq.com/document/path/91023)和[读取成员](https://developer.work.weixin.qq.com/document/path/90196)。
