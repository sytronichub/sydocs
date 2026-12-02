---
format: md
title: 申請開發者應用與 OAuth 接入
sidebar_position: 2
slug: /help/developers-and-api/developer-apps-and-oauth
---
### 一、建立應用

1. 登入後進入「開發者控制檯」→ 建立應用；
2. 填寫：應用名稱、簡介、主頁、**回撥地址**、用途說明；
3. 提交後進入稽核（1–3 個工作日）；
4. 透過後拿到 `client_id` 與 `client_secret`。

`client_secret` 只在建立時顯示一次，請立即儲存到服務端，不要寫進前端程式碼。

### 二、授權流程（Authorization Code）

1. 跳轉授權頁：
   `https://account.sytronichub.com/oauth/authorize?client_id=…&redirect_uri=…&scope=read&state=…`
2. 使用者同意後回撥到你的 `redirect_uri`，帶 `code` 與 `state`；
3. 服務端用 `code` 換令牌：

```bash
curl -X POST https://account.sytronichub.com/oauth/token \
  -H "Content-Type: application/json" \
  -d '{"client_id":"...","client_secret":"...","code":"...","grant_type":"authorization_code"}'
```

4. 之後每次呼叫帶 `Authorization: Bearer <access_token>`。

### 三、注意事項

- `redirect_uri` 必須與應用登記**完全一致**（含協議、埠、末尾斜槓）；
- `state` 必須校驗，防 CSRF；
- `code` 一次性，重複使用返回 `AUTH-1005` 類似錯誤；
- 令牌過期返回 `AUTH-1004`，需要重新整理或重新授權；
- 權限按 `scope` 申請，最小化原則。

### 四、錯誤定位

所有錯誤都有 `code`，對照 [錯誤碼對照表](/api/error-codes)。
