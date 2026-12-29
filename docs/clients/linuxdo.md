# LinuxDo

用于接入 LinuxDo Connect 登录。

## 申请步骤

1. 登录 [LinuxDo](https://linux.do/)，从左侧进入 Connect 页面。

   ![connect.png](../public/images/linuxdo/connect.png)

2. 进入开发者页面。

   ![dev.png](../public/images/linuxdo/dev.png)

3. 申请新接入。

   ![new.png](../public/images/linuxdo/new.png)

4. 填写信息并保存。

   ![save.png](../public/images/linuxdo/save.png)

5. 在应用详情页记录密钥。

   ![secrets.png](../public/images/linuxdo/secrets.png)

## 集成需要

- `Client ID`
- `Client Secret`
- `回调地址`

## 客户端

`LinuxDoOAuth20` 按 [Connect 的公开配置](https://connect.linux.do/.well-known/openid-configuration)使用 HTTP Basic 认证交换和刷新令牌，支持 `revoke_token()`。如需 OpenID Connect 权限，可显式传入 `scope=["openid", "profile", "email"]`。使用 PKCE 时选择 `S256`，将校验值保存在服务端。
