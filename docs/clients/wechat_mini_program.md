# 微信小程序

1. 在[微信公众平台](https://mp.weixin.qq.com/)获取小程序的 AppID 和 AppSecret，配置服务端请求域名。
2. 小程序调用 `wx.login()`，将返回的临时 `code` 通过 HTTPS 提交给自己的后端。
3. 后端使用 `WeChatMiniProgram` 换取登录会话，以应用 ID 和 `openid` 识别用户，签发自己的会话凭证。

```python
from fastapi_oauth20 import WeChatMiniProgram

client = WeChatMiniProgram(client_id="AppID", client_secret="AppSecret")


async def identify_user(code: str) -> str:
    session = await client.code_to_session(code)
    return session["openid"]
```

小程序流程无需重定向或 `FastAPIOAuth20` 依赖。请将 `session_key` 留在服务端，避免记录在日志中。授权码失效时重新调用 `wx.login()`。

参阅[小程序登录](https://developers.weixin.qq.com/miniprogram/dev/framework/open-ability/login.html)和[登录凭证校验](https://developers.weixin.qq.com/miniprogram/dev/server/API/user-login/api_code2session.html)。
