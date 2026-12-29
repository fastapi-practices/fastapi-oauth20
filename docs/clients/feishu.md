# 飞书

用于接入飞书开放平台 OAuth 登录。

## 申请步骤

1. 注册或登录 [飞书](https://www.feishu.cn/accounts/page/ug_register)。
2. 进入 [飞书开放平台](https://open.feishu.cn/) 控制台。

   ![dev.png](../public/images/feishu/dev.png)

3. 创建应用。

   ![new.png](../public/images/feishu/new.png)

4. 配置回调地址。

   ![callback.png](../public/images/feishu/callback.png)

5. 配置所需权限。

   ![permission.png](../public/images/feishu/permission.png)

6. 记录应用密钥。

   ![secrets.png](../public/images/feishu/secrets.png)

## 集成需要

- `Client ID`
- `Client Secret`
- `重定向 URL`

## 授权与刷新

`FeiShuOAuth20` 使用[新版授权页](https://open.feishu.cn/document/common-capabilities/sso/api/obtain-oauth-code)和 [OAuth v3 令牌接口](https://open.feishu.cn/document/uAjLw4CM/ukTMukTMukTM/authentication-management/access-token/get-user-access-token-v3)。App ID 和 App Secret 分别传给 `client_id`、`client_secret`。

默认申请 `contact:user.employee_id:readonly`、`contact:user.base:readonly` 和 `contact:user.email:readonly`。只申请应用已开通且实际需要的权限。传入 `scope=[]` 可省略增量授权参数。需要刷新时，先在后台启用离线访问并完成相应安全设置，再在授权时显式申请 `offline_access`。

```python
from fastapi_oauth20 import FeiShuOAuth20

client = FeiShuOAuth20(client_id="App ID", client_secret="App Secret")


async def login_url(state: str) -> str:
    return await client.get_authorization_url(
        "https://example.com/auth/feishu/callback",
        state=state,
        scope=["contact:user.base:readonly", "offline_access"],
    )
```

`get_userinfo()` 返回[用户信息](https://open.feishu.cn/document/uAjLw4CM/ukTMukTMukTM/reference/authen-v1/user_info/get)响应中的 `data`，可直接读取 `open_id`。每次[刷新](https://open.feishu.cn/document/uAjLw4CM/ukTMukTMukTM/authentication-management/access-token/refresh-user-access-token-v3)都要保存新返回的 `refresh_token`。
