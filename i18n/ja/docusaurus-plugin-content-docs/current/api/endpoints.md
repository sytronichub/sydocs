---
format: md
title: エンドポイント
sidebar_position: 3
slug: /api/endpoints
---

# エンドポイント

パスは `https://www.sytronichub.com` からの相対です。「匿名」と記載がない限り
認証が必要です。

## セッション

| メソッド | パス | 説明 |
|---|---|---|
| GET | `/api/app/boot/` | ハンドシェイク（匿名） |
| GET | `/api/app/auth/state/` | 現在のセッションとユーザー |
| POST | `/api/app/auth/login/` | パスワード／メールコードでログイン（匿名） |
| POST | `/api/app/auth/logout/` | ログアウト |
| POST | `/api/app/auth/oauth/exchange/` | アプリ内ログインのコード交換 |

## ユーザー

| メソッド | パス | 説明 |
|---|---|---|
| GET | `/api/app/me/` | 自分のプロフィール |
| GET | `/api/app/user/<uid またはユーザー名>/` | 公開プロフィール（匿名） |
| POST | `/api/app/user/<uid>/follow/` | フォロー／解除 |
| POST | `/api/app/block/<uid>/` | ブロック／解除 |
| POST | `/api/app/report/user/` | ユーザーを通報 |

## フィードと動画

| メソッド | パス | 説明 |
|---|---|---|
| GET | `/api/app/home-feed/?page=` | ホームフィード |
| GET | `/api/app/video/<id>/` | 動画詳細（再生数を加算） |
| GET | `/api/app/video/<id>/player/` | 副作用なしの再生 URL |
| POST | `/api/app/video/<id>/like/` | いいね |
| POST | `/api/app/video/<id>/favorite/` | お気に入り |
| POST | `/api/app/video/<id>/recommend/` | おすすめ |
| GET | `/api/app/video/<id>/comments/` | コメント一覧 |
| POST | `/api/app/video/<id>/comment/` | コメント投稿 |
| POST | `/api/app/comment/<id>/like/` | コメントへのいいね |

## 投稿

| メソッド | パス | 説明 |
|---|---|---|
| POST | `/api/app/publish/presign/` | R2 直アップロード URL の署名（`kind=video\|cover`） |
| POST | `/api/app/publish/video/` | アップロード済み key から記事作成（`is_draft=true` で下書き） |

## クリエイターセンター

| メソッド | パス | 説明 |
|---|---|---|
| GET | `/api/app/creator/works/?tab=video\|article&status=&page=` | 自分の作品（`approved/pending/rejected/private/draft`） |
| POST | `/api/app/creator/works/visibility/` | 公開範囲を変更 |
| POST | `/api/app/creator/works/delete/` | 作品を削除 |

## メッセージ

| メソッド | パス | 説明 |
|---|---|---|
| GET | `/api/app/messages/` | 通知（`sys_messages` を含む） |
| GET | `/api/app/announcements/` | お知らせ（匿名） |

## ソーシャルとライブラリ

| メソッド | パス | 説明 |
|---|---|---|
| GET | `/api/app/collections/` | お気に入りフォルダ |
| GET | `/api/app/history/` | 視聴履歴（日付でグループ化） |
| GET | `/api/app/security/` | セキュリティ設定と連携状況 |
| POST | `/api/app/social/unlink/` | 連携解除 |

## 開発者

| メソッド | パス | 説明 |
|---|---|---|
| POST | `/api/shortlink/` | 短縮リンク作成（Bearer） |
| GET | `/api/app/creator/transcode/` | 再トランスコード |

## 共通ルール

- 一覧は `page`（1 始まり）と `has_more`；
- セッションモードの書き込みは `X-CSRFToken` が必要；
- すべての応答に `ok`；
- エラーコードは [エラーコード一覧](/api/error-codes)。
