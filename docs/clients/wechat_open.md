# 微信开放平台

用于接入微信开放平台扫码登录。

## 申请步骤

1. 注册或登录 [微信开放平台](https://open.weixin.qq.com/)。
2. 创建网站应用。
3. 配置授权回调域名。
4. 审核通过后记录应用密钥。

## 集成需要

- `AppID`
- `AppSecret`
- 授权回调域名

## 客户端

`WeChatOpenOAuth20` 用于网站应用扫码登录。将[完整示例](../usage.md)中的客户端替换为该类，保留一次性 `state` 校验。默认权限为 `snsapi_login`。获取用户资料需要同时传入令牌和该用户的 OpenID。

```python
from fastapi_oauth20 import WeChatOpenOAuth20

client = WeChatOpenOAuth20(client_id="AppID", client_secret="AppSecret")


async def read_user(token: dict) -> dict:
    return await client.get_userinfo(token["access_token"], openid=token["openid"])
```

直接调用微信接口方法时，请检查返回值中的 `errcode`，非零表示请求失败。参阅[网站应用微信登录开发指南](https://developers.weixin.qq.com/doc/oplatform/Website_App/WeChat_Login/Wechat_Login.html)。
