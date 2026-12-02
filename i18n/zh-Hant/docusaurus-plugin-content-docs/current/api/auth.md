---
format: md
title: 認證與權限
sidebar_position: 2
slug: /api/auth
---

# 認證與權限

Sytronic Hub 有兩種憑證：

| 憑證 | 用在哪 | 怎麼帶 |
|---|---|---|
| 會話 Cookie（`sessionid`） | 網頁、App 內 WebView | 瀏覽器自動攜帶 |
| Bearer Token | 第三方應用 / 服務端呼叫 | `Authorization: Bearer <access_token>` |

## 一、帳號密碼登入（會話）

```bash
curl -s -c cookies.txt -X POST https://www.sytronichub.com/api/app/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"account":"your_username","password":"your_password"}'
```

成功返回使用者資訊；失敗返回：

- `AUTH-1003` 帳號或密碼不正確；
- `AUTH-1008` 嘗試次數過多（限流）；
- `AUTH-1013` 帳號已被封禁；
- `AUTH-1012` 帳號已登出。

### 郵箱驗證碼登入

```bash
# 1) 傳送驗證碼
curl -s -X POST https://www.sytronichub.com/api/app/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"account":"you@example.com","send_code":true}'

# 2) 用驗證碼登入
curl -s -c cookies.txt -X POST https://www.sytronichub.com/api/app/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"account":"you@example.com","code":"123456"}'
```

驗證碼 6 位、10 分鐘有效；錯誤或過期返回 `USER-2006`。

## 二、OAuth（第三方應用）

### 1. 授權碼

瀏覽器開啟：

```
https://account.sytronichub.com/oauth/authorize?client_id=<id>&redirect_uri=<url>&scope=read&state=<nonce>
```

使用者同意後回撥 `<redirect_uri>?code=...&state=...`。`state` 必須校驗，`code` 一次性。

### 2. 換 Token

```bash
curl -s -X POST https://account.sytronichub.com/oauth/token \
  -H "Content-Type: application/json" \
  -d '{
    "client_id": "<id>",
    "client_secret": "<secret>",
    "code": "<code>",
    "grant_type": "authorization_code"
  }'
```

響應：

```json
{ "ok": true, "access_token": "...", "expires_in": 3600, "refresh_token": "..." }
```

### 3. 使用

```bash
curl -s https://www.sytronichub.com/api/app/auth/state/ \
  -H "Authorization: Bearer <access_token>"
```

### 4. 重新整理

```bash
curl -s -X POST https://account.sytronichub.com/oauth/token \
  -H "Content-Type: application/json" \
  -d '{"grant_type":"refresh_token","refresh_token":"<token>","client_id":"<id>"}'
```

過期訪問返回 401 / `AUTH-1004`，重新整理或重新授權即可。

## 三、App 內第三方登入

App 不走瀏覽器跳轉，而是用內建 WebView 開啟授權頁，攔截 `syhub://oauth/<provider>?code=...`
回撥，再把 `code` 交給：

```bash
curl -s -b cookies.txt -X POST https://www.sytronichub.com/api/app/auth/oauth/exchange/ \
  -H "Content-Type: application/json" \
  -H "X-CSRFToken: <csrftoken>" \
  -d '{"provider":"github","code":"<one-time-code>"}'
```

服務端會把這個 `code` 換成會話，`code` 用過即失效（重複使用報 `AUTH-1005`）。

## 四、CSRF

寫操作（POST/PUT/PATCH/DELETE）在會話模式下需要：

```
X-CSRFToken: <csrftoken cookie 的值>
```

讀介面（GET/HEAD）與 Bearer Token 模式不需要。

## 五、權限模型

| 概念 | 說明 |
|---|---|
| 匿名 | 可讀公開內容與使用者資料 |
| 登入使用者 | 可互動（贊/藏/評/關注）、發佈內容 |
| 實名/繫結要求 | 部分寫操作要求完成實名或繫結第三方（返回 `PERM-1001`） |
| 應用 scope | 第三方應用按授權時申請的 `scope` 限制可訪問範圍 |
| 遮蔽/拉黑 | 被遮蔽雙方互相不可見，返回 `SOCIAL-5003` 等 |

## 六、退出

```bash
curl -s -b cookies.txt -X POST https://www.sytronichub.com/api/app/auth/logout/ \
  -H "X-CSRFToken: <csrftoken>"
```

Bearer Token 退出時把 refresh token 交給 `/api/oauth/revoke/`（見控制檯說明），
服務端會弔銷該 token。

## 常見錯誤

| 錯誤碼 | 含義 |
|---|---|
| `AUTH-1001` | 請先登入（未帶憑證或會話失效） |
| `AUTH-1004` | 登入資訊已過期 |
| `AUTH-1008` | 嘗試次數過多 |
| `PERM-1001` | 當前帳號無寫權限（需實名/繫結） |
| `SYS-9004` | 觸發限流 |
