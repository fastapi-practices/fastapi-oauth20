# 开源中国

用于接入 OSChina 第三方登录。

!!! warning

    2026-12-29 核对时，原开放平台文档返回 HTTP 404。访问 `/action/oauth2/authorize` 时，省略参数和使用示例应用 ID 的请求也都返回了 HTTP 404。此次未使用已注册的应用验证登录，无法据此判断接口是否已下线。下文保留历史接入步骤。

## 申请步骤

1. 登录 [开源中国](https://www.oschina.net/)。
2. 从页脚进入开放平台或文档入口。

   ![settings.png](../public/images/oschina/settings.png)

3. 创建应用。

   ![new.png](../public/images/oschina/new.png)

4. 填写信息并确认添加。

   ![save.png](../public/images/oschina/save.png)

5. 创建完成后记录密钥。

   ![secrets.png](../public/images/oschina/secrets.png)

## 集成需要

- `应用 ID`
- `应用私钥`
- `回调地址`

## 客户端

`OSChinaOAuth20` 使用[开源中国开放平台列出的接口](https://oschina.apifox.cn/)并指定 JSON 响应。刷新时建议传入与授权时一致的回调地址，例如 `await client.refresh_token(refresh_token, redirect_uri=redirect_uri)`。用户资料接口通过查询参数传递访问令牌，请在服务端日志中隐藏该参数。
