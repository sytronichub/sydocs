---
format: md
title: 呼び出し例
sidebar_position: 5
slug: /api/examples
---

# 呼び出し例

ハンドシェイク → ログイン → フィード → インタラクション → 投稿（任意）の一連の流れです。
例は `curl` ですが、他の言語でも同じヘッダーと JSON を送れば同じです。

## 0. 準備

```bash
BASE="https://www.sytronichub.com"
JAR="cookies.txt"
```

## 1. ハンドシェイク

```bash
curl -s "$BASE/api/app/boot/" -H "Accept-Language: ja" | jq .
```

## 2. ログイン

```bash
curl -s -c "$JAR" -X POST "$BASE/api/app/auth/login/" \
  -H "Content-Type: application/json" \
  -d '{"account":"your_username","password":"your_password"}' | jq .
```

```bash
CSRF=$(awk '$6=="csrftoken"{print $7}' "$JAR")
```

## 3. セッション確認

```bash
curl -s -b "$JAR" "$BASE/api/app/auth/state/" | jq '.user.username'
```

## 4. フィードを読む

```bash
curl -s -b "$JAR" "$BASE/api/app/home-feed/?page=1" | jq .
```

## 5. いいねとお気に入り

```bash
VIDEO=123

curl -s -b "$JAR" -X POST "$BASE/api/app/video/$VIDEO/like/" \
  -H "X-CSRFToken: $CSRF" -H "Content-Type: application/json" -d '{}' | jq .

curl -s -b "$JAR" -X POST "$BASE/api/app/video/$VIDEO/favorite/" \
  -H "X-CSRFToken: $CSRF" -H "Content-Type: application/json" -d '{}' | jq .
```

## 6. コメント

```bash
curl -s -b "$JAR" -X POST "$BASE/api/app/video/$VIDEO/comment/" \
  -H "X-CSRFToken: $CSRF" -H "Content-Type: application/json" \
  -d '{"content":"いいね"}' | jq .
```

## 7. フォロー

```bash
curl -s -b "$JAR" -X POST "$BASE/api/app/user/456/follow/" \
  -H "X-CSRFToken: $CSRF" -H "Content-Type: application/json" -d '{}' | jq .
```

## 8. 動画を投稿（直アップロード）

### 8.1 署名

```bash
SHA=$(sha256sum clip.mp4 | cut -d' ' -f1)

curl -s -b "$JAR" -X POST "$BASE/api/app/publish/presign/" \
  -H "X-CSRFToken: $CSRF" -H "Content-Type: application/json" \
  -d "{\"filename\":\"clip.mp4\",\"sha256\":\"$SHA\",\"kind\":\"video\"}" | jq .
```

`upload_url` と `r2_key` が返ります。

### 8.2 アップロード

```bash
curl -s -X PUT "<upload_url>" -H "Content-Type: video/mp4" --upload-file clip.mp4
```

### 8.3 記事作成

```bash
curl -s -b "$JAR" -X POST "$BASE/api/app/publish/video/" \
  -H "X-CSRFToken: $CSRF" -H "Content-Type: application/json" \
  -d '{"r2_key":"<r2_key>","title":"はじめての動画","description":"テスト","visibility":"public"}' | jq .
```

審査前は `pending` です。下書きにする場合は `"is_draft": true` を付けます。

## 9. エラー処理

```bash
resp=$(curl -s -b "$JAR" -X POST "$BASE/api/app/video/$VIDEO/like/" \
  -H "X-CSRFToken: $CSRF" -H "Content-Type: application/json" -d '{}')

echo "$resp" | jq -r 'if .ok then "ok" else "\(.code): \(.message)" end'
```

| ルール | 理由 |
|---|---|
| `code` で判定 | `message` は言語や文言で変わる |
| 429 は待機 | `Retry-After` に従う |
| 4xx はリトライしない | まずパラメータか権限を修正 |
| 書き込みは冪等に | 投稿時は同じ `r2_key` を使う |

全一覧: [エラーコード一覧](/api/error-codes)。
