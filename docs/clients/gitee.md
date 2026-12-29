# Gitee

用于接入 Gitee 第三方登录。

## 申请步骤

1. 登录 [Gitee](https://gitee.com/)，进入个人设置页。

   ![settings.png](../public/images/gitee/settings.png)

2. 进入第三方应用页面。

   ![dev.png](../public/images/gitee/dev.png)

3. 创建应用。

   ![new.png](../public/images/gitee/new.png)

4. 填写应用信息并提交。

!!! warning

    如需获取邮箱，请勾选 `emails` 权限。

   ![save.png](../public/images/gitee/save.png)

5. 创建完成后记录密钥。

   ![secrets.png](../public/images/gitee/secrets.png)

## 集成需要

- `Client ID`
- `Client Secret`
- `应用回调地址`

## 客户端

`GiteeOAuth20` 使用 [Gitee OAuth 授权码流程](https://gitee.com/api/v5/oauth_doc)和 [API v5](https://gitee.com/api/v5/swagger)。默认申请 `user_info`。应用已获邮箱权限时，可向 `get_authorization_url()` 传入 `scope=["user_info", "emails"]`。令牌过期后调用 `await client.refresh_token(refresh_token)` 并保存新凭证。
