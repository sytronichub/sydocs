---
format: md
title: 申请开发者应用与 OAuth 接入
sidebar_position: 2
slug: /help/developers-and-api/developer-apps-and-oauth
---
### 一、创建应用

1. 登录后进入「开发者控制台」→ 创建应用；
2. 填写：应用名称、简介、主页、**回调地址**、用途说明；
3. 提交后进入审核（1–3 个工作日）；
4. 通过后拿到 `client_id` 与 `client_secret`。

`client_secret` 只在创建时显示一次，请立即保存到服务端，不要写进前端代码。

### 二、授权流程（Authorization Code）

1. 跳转授权页：
   `https://account.sytronichub.com/oauth/authorize?client_id=…&redirect_uri=…&scope=read&state=…`
2. 用户同意后回调到你的 `redirect_uri`，带 `code` 与 `state`；
3. 服务端用 `code` 换令牌：

```bash
curl -X POST https://account.sytronichub.com/oauth/token \
  -H "Content-Type: application/json" \
  -d '{"client_id":"...","client_secret":"...","code":"...","grant_type":"authorization_code"}'
```

4. 之后每次调用带 `Authorization: Bearer <access_token>`。

### 三、注意事项

- `redirect_uri` 必须与应用登记**完全一致**（含协议、端口、末尾斜杠）；
- `state` 必须校验，防 CSRF；
- `code` 一次性，重复使用返回 `AUTH-1005` 类似错误；
- 令牌过期返回 `AUTH-1004`，需要刷新或重新授权；
- 权限按 `scope` 申请，最小化原则。

### 四、错误定位

所有错误都有 `code`，对照 [错误码对照表](/api/error-codes)。
