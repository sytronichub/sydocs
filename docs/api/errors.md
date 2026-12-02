---
format: md
title: 错误码
sidebar_position: 4
slug: /api/errors
---
## 通用约定



### 分页



列表默认每页 20 条，使用 page 参数翻页；响应包含 count、next、previous、results。



### 限流



| 身份 | 限额 |
| --- | --- |
| 匿名 | 120 / 分钟 |
| 已登录用户 | 600 / 分钟 |
| Token 获取 / 刷新 | 10 / 分钟 |



### 状态码



| 状态码 | 含义 |
| --- | --- |
| 400 | 请求参数不合法 |
| 401 | 未登录或 Token 无效 |
| 403 | 已登录但无权限 |
| 404 | 资源不存在或不可见 |
| 429 | 触发限流，请按 Retry-After 重试 |
