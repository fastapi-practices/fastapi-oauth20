# Google

用于接入 Google OAuth 2.0 登录。

## 申请步骤

1. 登录 [Google 开发者中心](https://console.developers.google.com/apis/dashboard)。
2. 创建或选择项目。

   ![dev.png](../public/images/google/dev.png)

3. 创建 OAuth 客户端凭据。

   ![new.png](../public/images/google/new.png)

4. 填写应用信息和重定向 URI。

   ![save.png](../public/images/google/save.png)

5. 创建完成后记录密钥。

   ![secrets.png](../public/images/google/secrets.png)

## 集成需要

- `客户端 ID`
- `客户端密钥`
- `重定向 URI`

## 客户端

`GoogleOAuth20` 使用 Google [OpenID Connect](https://developers.google.com/identity/openid-connect/openid-connect) 的 UserInfo 接口。用 `sub` 识别用户，用 `email_verified` 判断邮箱是否验证。客户端同时提供旧字段 `id` 和 `verified_email`。

如需刷新令牌，生成登录地址时传入 `access_type="offline"`，必要时使用 `prompt="consent"` 重新征得同意。刷新响应中没有新 `refresh_token` 时保留原值。撤销授权可调用 `await client.revoke_token(token)`。
