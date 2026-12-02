---
format: md
title: 短鏈服務與域名登記
sidebar_position: 3
slug: /help/developers-and-api/short-links
---
### 為什麼要登記域名

短鏈會做跳轉，為防止被濫用做釣魚跳板，跳轉目標域名需要先登記並透過稽核。

### 登記流程

1. 開發者控制檯 → 短鏈 → 域名登記；
2. 填寫域名（如 `example.com`），說明用途；
3. 稽核透過後該域名下的連結才能建立短鏈。

### 建立與使用

```bash
curl -X POST https://www.sytronichub.com/api/shortlink/ \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"url":"https://example.com/post/1"}'
```

返回 `{"ok": true, "short_url": "https://sy.hub/abc123"}`。

### 報錯

| 錯誤碼 | 含義 | 處理 |
|---|---|---|
| `SYS-9007` | 域名未登記、稽核未透過或已停用 | 先在控制檯登記域名 |
| `SYS-9008` | 短鏈不存在或已失效 | 檢查短碼，或重新建立 |
| `SYS-9009` | 目標地址不合規，或指向短鏈服務自身 | 換成合法目標地址 |
| `SYS-9004` | 操作過於頻繁 | 降低建立頻率 |

### 統計

控制檯可檢視每個短鏈的點選量、來源、地區分佈；資料按天聚合，保留期以控制檯說明為準。
