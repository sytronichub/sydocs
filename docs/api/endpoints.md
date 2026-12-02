---
format: md
title: 接口
sidebar_position: 3
slug: /api/endpoints
---
## 常用端点



完整列表以 API 根返回为准；下表是最常用的资源入口。所有请求都使用 `https://api.sytronichub.com/` 作为根地址。



| 资源 | 路径 | 读权限 | 写权限 |
| --- | --- | --- | --- |
| 视频 | https://api.sytronichub.com/v1/videos/ | 公开 | 作者 |
| 图文 | https://api.sytronichub.com/v1/articles/ | 公开 | 作者 |
| 动态 | https://api.sytronichub.com/v1/feeds/ | 公开 | 作者 |
| 评论 | https://api.sytronichub.com/v1/comments/ | 公开 | 登录用户 |
| 分类 / 标签 | https://api.sytronichub.com/v1/categories/ https://api.sytronichub.com/v1/tags/ | 公开 | — |
| 用户 | https://api.sytronichub.com/v1/users/ | 公开资料 | — |
| 收藏夹 | https://api.sytronichub.com/v1/collections/ | 公开收藏夹 | 本人 |
| 公告 / 更新日志 | https://api.sytronichub.com/v1/announcements/ https://api.sytronichub.com/v1/changelogs/ | 公开 | — |

                info视频列表接口按 id 查询单个视频；文章、动态、评论等列表使用标准分页。写操作通常需要作者或管理员权限。
