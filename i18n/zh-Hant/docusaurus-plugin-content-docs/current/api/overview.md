---
format: md
title: 概覽與快速開始
sidebar_position: 1
slug: /api/overview
---

# 概覽與快速開始

Sytronic Hub 提供一套 REST/JSON API，用來讀寫站內的影片、圖文、動態、留言、彈幕、
使用者資料與互動資料。網頁端、iOS、Android 與第三方應用使用的是同一套介面。

## 基本資訊

| 項目 | 值 |
|---|---|
| 主站 | `https://www.sytronichub.com` |
| API 前綴 | `/api/app/` |
| 資料格式 | JSON（`Content-Type: application/json`） |
| 編碼 | UTF-8 |
| 語言 | 請求標頭 `Accept-Language`（如 `zh-Hant`、`en`、`ja`） |
| 認證 | 工作階段 Cookie（網頁）或 `Authorization: Bearer <token>`（第三方應用） |
| 錯誤格式 | `{"ok": false, "code": "AUTH-1003", "message": "帳號或密碼不正確"}` |

## 5 分鐘上手

### 1. 握手，取得站點資訊

```bash
curl -s https://www.sytronichub.com/api/app/boot/ \
  -H "Accept-Language: zh-Hant"
```

`boot` 回傳站點設定、帳號站點位址、聊天位址與介面路徑表。

### 2. 登入

```bash
curl -s -c cookies.txt -X POST https://www.sytronichub.com/api/app/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"account": "your_username", "password": "your_password"}'
```

### 3. 確認登入狀態

```bash
curl -s -b cookies.txt https://www.sytronichub.com/api/app/auth/state/
```

### 4. 讀取推薦流

```bash
curl -s -b cookies.txt "https://www.sytronichub.com/api/app/home-feed/?page=1"
```

### 5. 互動

```bash
curl -s -b cookies.txt -X POST https://www.sytronichub.com/api/app/video/123/like/ \
  -H "X-CSRFToken: <從 cookie 取得的 csrftoken>" \
  -H "Content-Type: application/json" -d '{}'
```

## 寫入操作與 CSRF

工作階段模式的寫入（POST/PUT/DELETE）需帶 `X-CSRFToken`；Bearer Token 模式不需要。

## 分頁

列表介面使用 `page`（從 1 開始），回應含 `has_more`：

```json
{ "ok": true, "items": [], "page": 1, "has_more": false }
```

## 限流

超出限制回傳 HTTP 429 與 `SYS-9004`，請依 `Retry-After` 退避重試。

## 錯誤處理

所有錯誤都帶穩定的 `code`，完整列表見 [錯誤碼對照表](/api/error-codes)。
`message` 為面向使用者的文案，請勿用於邏輯判斷。

## 下一步

- [認證與權限](/api/auth)
- [常用端點](/api/endpoints)
- [錯誤處理](/api/errors)
- [呼叫範例](/api/examples)
