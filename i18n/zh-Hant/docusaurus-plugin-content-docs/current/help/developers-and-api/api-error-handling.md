---
format: md
title: API 錯誤處理與除錯建議
sidebar_position: 4
slug: /help/developers-and-api/api-error-handling
---
### 統一錯誤格式

```json
{ "ok": false, "code": "AUTH-1003", "message": "帳號或密碼不正確" }
```

- `code` 穩定，可用於程式判斷與埋點；
- `message` 面向使用者，可能隨文案調整，**不要用於邏輯判斷**；
- HTTP 狀態碼與錯誤碼同時給出（如 401/403/404/429/500/503）。

### 字首含義

| 字首 | 業務域 | 常見場景 |
|---|---|---|
| `AUTH` | 登入與會話 | 未登入、令牌過期 |
| `USER` | 帳號與資料 | 使用者不存在、使用者名稱重複 |
| `CONTENT` | 內容與評論 | 內容不存在、稽核中 |
| `MEDIA` | 圖片與媒體 | 格式/大小不符 |
| `SOCIAL` | 社交與收藏 | 收藏夾、私信 |
| `SEARCH` | 搜尋 | 關鍵詞為空 |
| `NOTIFY` | 通知與郵件 | 傳送失敗 |
| `PAY` | 粒子與助力 | 餘額不足 |
| `SYS` | 系統與訪問 | 限流、資源不存在、地區限制 |

完整列表：[錯誤碼對照表](/api/error-codes)。

### 除錯步驟

1. 先看 HTTP 狀態碼定位大類（4xx 引數/權限，5xx 服務端）；
2. 再看 `code` 精確定位；
3. 檢查請求頭：`Authorization`、`Content-Type`、`Accept-Language`；
4. 檢查時間戳與簽名（若有）是否過期；
5. 429 時按 `Retry-After` 退避，不要立刻重試。

### 重試策略

- 5xx 與網路錯誤：指數退避重試，最多 3 次；
- 4xx：不要重試，先修引數；
- 寫操作（發佈、助力）重試前先確認冪等 key，避免重複建立。
