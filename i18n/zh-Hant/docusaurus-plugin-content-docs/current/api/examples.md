---
format: md
title: 呼叫示例
sidebar_position: 5
slug: /api/examples
---

# 呼叫示例

下面是一條完整鏈路：握手 → 登入 → 讀流 → 互動 → 發佈（選做）。
示例用 `curl`，其它語言把同樣的請求頭與 JSON 體照搬即可。

## 0. 準備

```bash
BASE="https://www.sytronichub.com"
JAR="cookies.txt"
```

## 1. 握手

```bash
curl -s "$BASE/api/app/boot/" -H "Accept-Language: zh-Hans" | jq .
```

返回裡有介面路徑表與帳號站點地址，客戶端據此拼接後續 URL。

## 2. 登入

```bash
curl -s -c "$JAR" -X POST "$BASE/api/app/auth/login/" \
  -H "Content-Type: application/json" \
  -H "Accept-Language: zh-Hans" \
  -d '{"account":"your_username","password":"your_password"}' | jq .
```

登入後 `cookies.txt` 裡會有 `sessionid` 與 `csrftoken`。

```bash
CSRF=$(awk '$6=="csrftoken"{print $7}' "$JAR")
```

## 3. 確認登入態

```bash
curl -s -b "$JAR" "$BASE/api/app/auth/state/" | jq '.user.username'
```

## 4. 讀資訊流

```bash
curl -s -b "$JAR" "$BASE/api/app/home-feed/?page=1" | jq .
```

翻頁：

```bash
for p in 1 2 3; do
  curl -s -b "$JAR" "$BASE/api/app/home-feed/?page=$p" | jq .
done
```

## 5. 點贊與收藏

```bash
VIDEO=123

curl -s -b "$JAR" -X POST "$BASE/api/app/video/$VIDEO/like/" \
  -H "X-CSRFToken: $CSRF" -H "Content-Type: application/json" -d '{}' | jq .

curl -s -b "$JAR" -X POST "$BASE/api/app/video/$VIDEO/favorite/" \
  -H "X-CSRFToken: $CSRF" -H "Content-Type: application/json" -d '{}' | jq .
```

返回裡的 `count` / `state` 可以直接用來更新 UI。

## 6. 發評論

```bash
curl -s -b "$JAR" -X POST "$BASE/api/app/video/$VIDEO/comment/" \
  -H "X-CSRFToken: $CSRF" -H "Content-Type: application/json" \
  -d '{"content":"支援一下"}' | jq .
```

## 7. 關注使用者

```bash
curl -s -b "$JAR" -X POST "$BASE/api/app/user/456/follow/" \
  -H "X-CSRFToken: $CSRF" -H "Content-Type: application/json" -d '{}' | jq .
```

## 8. 發佈影片（直傳）

### 8.1 簽名

```bash
SHA=$(sha256sum clip.mp4 | cut -d' ' -f1)

curl -s -b "$JAR" -X POST "$BASE/api/app/publish/presign/" \
  -H "X-CSRFToken: $CSRF" -H "Content-Type: application/json" \
  -d "{\"filename\":\"clip.mp4\",\"sha256\":\"$SHA\",\"kind\":\"video\"}" | jq .
```

得到 `upload_url` 與 `r2_key`。

### 8.2 直傳

```bash
curl -s -X PUT "<upload_url>" \
  -H "Content-Type: video/mp4" \
  --upload-file clip.mp4
```

### 8.3 建稿

```bash
curl -s -b "$JAR" -X POST "$BASE/api/app/publish/video/" \
  -H "X-CSRFToken: $CSRF" -H "Content-Type: application/json" \
  -d '{
    "r2_key": "<r2_key>",
    "title": "我的第一條影片",
    "description": "測試發佈",
    "visibility": "public"
  }' | jq .
```

建稿後狀態為待審（`pending`），稽核透過後進入推薦。想先存草稿就加 `"is_draft": true`。

## 9. 處理錯誤

```bash
resp=$(curl -s -b "$JAR" -X POST "$BASE/api/app/video/$VIDEO/like/" \
  -H "X-CSRFToken: $CSRF" -H "Content-Type: application/json" -d '{}')

echo "$resp" | jq -r 'if .ok then "ok" else "\(.code): \(.message)" end'
```

| 建議 | 說明 |
|---|---|
| 用 `code` 判斷 | `message` 會隨語言/文案變化 |
| 429 退避 | 讀 `Retry-After`，指數退避重試 |
| 4xx 不重試 | 先修引數或權限 |
| 寫操作冪等 | 發佈用同一個 `r2_key`，避免重複建稿 |

錯誤碼全表：[錯誤碼對照表](/api/error-codes)。
