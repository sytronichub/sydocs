---
format: md
title: 認証と権限
sidebar_position: 2
slug: /api/auth
---

# 認証と権限

Sytronic Hub には 2 種類の資格情報があります。

| 資格情報 | 用途 | 送り方 |
|---|---|---|
| セッション Cookie（`sessionid`） | Web、アプリ内 WebView | ブラウザが自動送信 |
| Bearer トークン | サードパーティアプリ、サーバー | `Authorization: Bearer <access_token>` |

## 1. パスワードログイン（セッション）

```bash
curl -s -c cookies.txt -X POST https://www.sytronichub.com/api/app/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"account":"your_username","password":"your_password"}'
```

主な失敗:

- `AUTH-1003` アカウントまたはパスワードが違う
- `AUTH-1008` 試行回数が多すぎる（レート制限）
- `AUTH-1013` アカウントが凍結されている
- `AUTH-1012` アカウントが削除済み

### メールコードでログイン

```bash
# コード送信
curl -s -X POST https://www.sytronichub.com/api/app/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"account":"you@example.com","send_code":true}'

# コードでログイン
curl -s -c cookies.txt -X POST https://www.sytronichub.com/api/app/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"account":"you@example.com","code":"123456"}'
```

コードは 6 桁・有効期限 10 分。誤りまたは期限切れは `USER-2006`。

## 2. OAuth（サードパーティアプリ）

### 認可コード

```
https://account.sytronichub.com/oauth/authorize?client_id=<id>&redirect_uri=<url>&scope=read&state=<nonce>
```

同意後 `<redirect_uri>?code=...&state=...` に戻ります。`state` は必ず検証し、
`code` は 1 回限りです。

### トークン交換

```bash
curl -s -X POST https://account.sytronichub.com/oauth/token \
  -H "Content-Type: application/json" \
  -d '{"client_id":"<id>","client_secret":"<secret>","code":"<code>","grant_type":"authorization_code"}'
```

```json
{ "ok": true, "access_token": "...", "expires_in": 3600, "refresh_token": "..." }
```

### 呼び出し

```bash
curl -s https://www.sytronichub.com/api/app/auth/state/ \
  -H "Authorization: Bearer <access_token>"
```

### リフレッシュ

```bash
curl -s -X POST https://account.sytronichub.com/oauth/token \
  -H "Content-Type: application/json" \
  -d '{"grant_type":"refresh_token","refresh_token":"<token>","client_id":"<id>"}'
```

期限切れは 401 / `AUTH-1004`。

## 3. アプリ内サードパーティログイン

アプリは WebView で認可ページを開き、`syhub://oauth/<provider>?code=...` を横取りして
一度限りのコードを交換します。

```bash
curl -s -b cookies.txt -X POST https://www.sytronichub.com/api/app/auth/oauth/exchange/ \
  -H "Content-Type: application/json" \
  -H "X-CSRFToken: <csrftoken>" \
  -d '{"provider":"github","code":"<one-time-code>"}'
```

コードの再利用は `AUTH-1005`。

## 4. CSRF

セッションモードの書き込みには `X-CSRFToken`（`csrftoken` Cookie の値）が必要です。
GET/HEAD と Bearer トークンでは不要。

## 5. 権限

| 概念 | 意味 |
|---|---|
| 匿名 | 公開コンテンツとプロフィールを閲覧可能 |
| ログイン済み | インタラクションと投稿が可能 |
| 本人確認／連携 | 一部の書き込みに必要（`PERM-1001`） |
| アプリ scope | サードパーティのアクセス範囲 |
| ブロック | 相互に不可視（`SOCIAL-5003`） |

## 6. ログアウト

```bash
curl -s -b cookies.txt -X POST https://www.sytronichub.com/api/app/auth/logout/ \
  -H "X-CSRFToken: <csrftoken>"
```

Bearer トークンの場合は開発者コンソールに記載の失効エンドポイントに
リフレッシュトークンを渡してください。
