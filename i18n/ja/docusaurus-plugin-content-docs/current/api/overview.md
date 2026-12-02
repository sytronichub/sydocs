---
format: md
title: API ドキュメント概要
sidebar_position: 1
slug: /api/overview
---

# API ドキュメント概要

Sytronic Hub は、動画・投稿・モーメント・コメント・弾幕・ユーザーデータ・
インタラクションを扱う REST/JSON API を提供しています。Web、iOS、Android、
サードパーティアプリはすべて同じ API を使います。

## 基本情報

| 項目 | 値 |
|---|---|
| ベース URL | `https://www.sytronichub.com` |
| API プレフィックス | `/api/app/` |
| 形式 | JSON（`Content-Type: application/json`） |
| 文字コード | UTF-8 |
| 言語 | `Accept-Language` ヘッダー（`ja`、`zh-Hans`、`en` など） |
| 認証 | セッション Cookie（Web）または `Authorization: Bearer <token>`（アプリ） |
| エラー形式 | `{"ok": false, "code": "AUTH-1003", "message": "..."}` |

## 5 分でわかるクイックスタート

### 1. ハンドシェイク

```bash
curl -s https://www.sytronichub.com/api/app/boot/ \
  -H "Accept-Language: ja"
```

### 2. ログイン

```bash
curl -s -c cookies.txt -X POST https://www.sytronichub.com/api/app/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"account": "your_username", "password": "your_password"}'
```

### 3. セッション確認

```bash
curl -s -b cookies.txt https://www.sytronichub.com/api/app/auth/state/
```

### 4. フィードを取得

```bash
curl -s -b cookies.txt "https://www.sytronichub.com/api/app/home-feed/?page=1"
```

### 5. いいね

```bash
curl -s -b cookies.txt -X POST https://www.sytronichub.com/api/app/video/123/like/ \
  -H "X-CSRFToken: <cookie の csrftoken>" \
  -H "Content-Type: application/json" -d '{}'
```

## 書き込みと CSRF

セッションモードの書き込み（POST/PUT/DELETE）には `X-CSRFToken` が必要です。
Bearer トークンの場合は不要です。

## ページネーション

一覧 API は `page`（1 始まり）を受け取り、`has_more` を返します。

## レート制限

上限を超えると HTTP 429 と `SYS-9004` を返します。`Retry-After` に従って待機してください。

## エラー

すべてのエラーには安定した `code` が付きます。全文は
[エラーコード一覧](/api/error-codes) を参照してください。

## 次に読む

- [認証と権限](/api/auth)
- [エンドポイント](/api/endpoints)
- [エラー処理](/api/errors)
- [呼び出し例](/api/examples)
