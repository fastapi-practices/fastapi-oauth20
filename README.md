# FastAPI OAuth 2.0

![GitHub Workflow Status (with event)](https://img.shields.io/github/actions/workflow/status/fastapi-practices/fastapi-oauth20/test.yml?logo=github)
[![GitHub](https://img.shields.io/github/license/fastapi-practices/fastapi-oauth20)](https://github.com/fastapi-practices/fastapi-oauth20/blob/master/LICENSE)
![GitHub release (with filter)](https://img.shields.io/github/v/release/fastapi-practices/fastapi-oauth20)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)

在 FastAPI 中异步授权 OAuth 2.0 客户端

支持 GitHub、Google、LinuxDo、Gitee、开源中国、飞书、微信公众号、微信开放平台、企业微信扫码、钉钉和 QQ 登录。另提供微信小程序登录凭证校验。详见[客户端清单](docs/status.md)和[回调示例](docs/usage.md)。

## Download

```shell
pip install fastapi-oauth20
```

## Docs

[fastapi oauth20](https://fastapi-practices.github.io/fastapi-oauth20/)

## Demo

查看完整的示例项目：[fastapi-oauth20-demo](https://github.com/fastapi-practices/fastapi-oauth20-demo)

该示例项目展示了如何在实际应用中使用 fastapi-oauth20，包括：

- 多个 OAuth2 提供商的集成示例
- 完整的授权流程实现
- 用户信息获取和处理
- 错误处理最佳实践

## Development

```shell
uv sync
uv run prek install
uv run prek run --all-files --show-diff-on-failure
```
