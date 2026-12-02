---
format: md
title: 认证
sidebar_position: 2
slug: /api/auth
---
## 认证与权限

所有请求的 API 根地址：`https://api.sytronichub.com/`。



| 方式 | 请求头 | 适用 |
| --- | --- | --- |
| JWT | Authorization: Bearer <access> | 第三方客户端、移动端、桌面端 |
| Session | Cookie: sessionid | 同源网页 / 调试 |
| Public | 无需认证 | 只读的公开内容 |



### Token 端点



| 方法 | 路径 | 说明 |
| --- | --- | --- |
| POST | https://api.sytronichub.com/v1/token/ | 用 username / password 获取 access + refresh |
| POST | https://api.sytronichub.com/v1/token/refresh/ | 用 refresh 获取新的 access |

                warningToken 端点有独立的 10 次 / 分钟限流。不要把 client secret、密码或 refresh token 写进前端代码。
