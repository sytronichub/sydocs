---
format: md
title: 常用端點
sidebar_position: 3
slug: /api/endpoints
---

# 常用端點

下面按業務分組列出常用介面。所有路徑均相對主站 `https://www.sytronichub.com`，
除標註「匿名」外都需要登入。

## 啟動與會話

| 方法 | 路徑 | 說明 |
|---|---|---|
| GET | `/api/app/boot/` | 啟動握手：站點資訊、帳號站點、介面路徑表（匿名） |
| GET | `/api/app/auth/state/` | 當前登入態與使用者資訊 |
| POST | `/api/app/auth/login/` | 帳號密碼 / 郵箱驗證碼登入（匿名） |
| POST | `/api/app/auth/logout/` | 退出登入 |
| POST | `/api/app/auth/oauth/exchange/` | App 內第三方登入，一次性 code 換會話 |

## 使用者與資料

| 方法 | 路徑 | 說明 |
|---|---|---|
| GET | `/api/app/me/` | 我的資料 |
| GET | `/api/app/user/<uid或使用者名稱>/` | 他人資料（匿名可讀） |
| POST | `/api/app/user/<uid>/follow/` | 關注 / 取關 |
| POST | `/api/app/block/<uid>/` | 遮蔽 / 取消遮蔽 |
| POST | `/api/app/report/user/` | 舉報使用者 |

## 資訊流與影片

| 方法 | 路徑 | 說明 |
|---|---|---|
| GET | `/api/app/home-feed/?page=` | 首頁資訊流（推薦 / 關注） |
| GET | `/api/app/video/<id>/` | 影片詳情（會累加播放量） |
| GET | `/api/app/video/<id>/player/` | 零副作用取播放地址（預載入用） |
| POST | `/api/app/video/<id>/like/` | 點贊 / 取消點贊 |
| POST | `/api/app/video/<id>/favorite/` | 收藏 / 取消收藏 |
| POST | `/api/app/video/<id>/recommend/` | 推薦 / 取消推薦 |
| GET | `/api/app/video/<id>/comments/` | 評論列表（分頁） |
| POST | `/api/app/video/<id>/comment/` | 發表評論 |
| POST | `/api/app/comment/<id>/like/` | 評論點贊 |

## 發佈

| 方法 | 路徑 | 說明 |
|---|---|---|
| POST | `/api/app/publish/presign/` | 簽名 R2 直傳地址（`kind=video\|cover`） |
| POST | `/api/app/publish/video/` | 用已上傳的 key 建稿（可 `is_draft=true` 存草稿） |

上傳流程：`presign` 拿簽名地址 → 客戶端 PUT 檔案 → 用返回的 `r2_key` 調 `publish/video/`。
檔案不經過應用伺服器。

## 創作中心

| 方法 | 路徑 | 說明 |
|---|---|---|
| GET | `/api/app/creator/works/?tab=video\|article&status=&page=` | 我的作品（`status` 支援 `approved/pending/rejected/private/draft`） |
| POST | `/api/app/creator/works/visibility/` | 修改作品可見性 |
| POST | `/api/app/creator/works/delete/` | 刪除作品 |

## 訊息與公告

| 方法 | 路徑 | 說明 |
|---|---|---|
| GET | `/api/app/messages/` | 站內訊息（含 `sys_messages` 系統通知） |
| GET | `/api/app/announcements/` | 站點公告（匿名） |

## 社交與收藏

| 方法 | 路徑 | 說明 |
|---|---|---|
| GET | `/api/app/collections/` | 收藏夾列表（含資料夾與影片） |
| GET | `/api/app/history/` | 觀看歷史（按日期分組） |
| GET | `/api/app/security/` | 安全設定與第三方帳號繫結狀態 |
| POST | `/api/app/social/unlink/` | 解綁第三方帳號 |

## 開發者

| 方法 | 路徑 | 說明 |
|---|---|---|
| POST | `/api/shortlink/` | 建立短鏈（Bearer Token） |
| GET | `/api/app/creator/transcode/` | 重新觸發轉碼 |

## 通用約定

- 列表介面統一 `page` 從 1 開始，返回包含 `has_more`；
- 寫操作在會話模式下需要 `X-CSRFToken`；
- 所有響應都帶 `ok` 欄位；
- 錯誤碼見 [錯誤碼對照表](/api/error-codes)。
