# 客户端状态

“已支持”表示当前版本提供对应的客户端。测试使用模拟响应，未覆盖第三方平台的真实登录流程。点击平台名称查看申请步骤和接入说明。

| 平台 | 客户端支持 | 导入名 | 用户标识 | 刷新令牌 |
| --- | --- | --- | --- | --- |
| [GitHub](clients/github.md) | 已支持 | `GitHubOAuth20` | `id` | 无 |
| [Google](clients/google.md) | 已支持 | `GoogleOAuth20` | `sub` | 支持 |
| [LinuxDo](clients/linuxdo.md) | 已支持 | `LinuxDoOAuth20` | `id` | 支持 |
| [Gitee](clients/gitee.md) | 已支持 | `GiteeOAuth20` | `id` | 支持 |
| [开源中国](clients/oschina.md) | 已支持 | `OSChinaOAuth20` | `id` | 支持 |
| [飞书](clients/feishu.md) | 已支持 | `FeiShuOAuth20` | `open_id` | 需授权 `offline_access` |
| [微信公众号](clients/wechat_mp.md) | 已支持 | `WeChatMpOAuth20` | `openid` | 支持 |
| [微信开放平台](clients/wechat_open.md) | 已支持 | `WeChatOpenOAuth20` | `openid` | 支持 |
| [微信小程序](clients/wechat_mini_program.md) | 已支持 | `WeChatMiniProgram` | `openid` | 重新登录 |
| [企业微信二维码登录](clients/wechat_work.md) | 已支持 | `WeChatWorkOAuth20` | `userid` | 自动更新应用凭证 |
| [钉钉](clients/dingtalk.md) | 已支持 | `DingTalkOAuth20` | `openId` | 支持 |
| [QQ](clients/qq.md) | 已支持 | `QQOAuth20` | `openid` | 支持 |

接入开源中国前，请查看[授权入口的 HTTP 404 记录](clients/oschina.md)。

所有类均从 `fastapi_oauth20` 导入。除微信小程序外，可在 [FastAPI 回调](usage.md) 中使用 `FastAPIOAuth20`。Google 和 LinuxDo 还提供 `revoke_token()`。

同一平台下有多个应用或企业时，请把应用 ID 或企业 ID 加入用户绑定键。需要其他平台支持时，欢迎提交 [Issue](https://github.com/fastapi-practices/fastapi-oauth20/issues)。
