# 微信公众号网页授权

`WeChatMpOAuth20` 对应微信内置浏览器中的公众号网页授权。小程序调用 `wx.login()` 时请使用[微信小程序](wechat_mini_program.md)客户端。

1. 登录[微信公众平台](https://mp.weixin.qq.com/)，确认服务号已具备网页授权权限。
2. 在公众号设置中配置网页授权域名，完成文件验证。
3. 从开发设置获取 AppID 和 AppSecret，将密钥保存在服务端。

```python
from fastapi_oauth20 import WeChatMpOAuth20

client = WeChatMpOAuth20(client_id="AppID", client_secret="AppSecret")


async def read_user(token: dict) -> dict:
    return await client.get_userinfo(token["access_token"], openid=token["openid"])
```

在[完整示例](../usage.md)中替换客户端并使用上面的函数读取资料。默认权限为 `snsapi_userinfo`。只需识别用户时，生成授权地址可传 `scope=["snsapi_base"]`，回调后使用 `token["openid"]`，跳过读取用户资料。

直接调用微信接口方法时，请检查返回值中的 `errcode`，非零表示请求失败。参阅[微信网页授权](https://developers.weixin.qq.com/doc/service/guide/h5/auth.html)。
