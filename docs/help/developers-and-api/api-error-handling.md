---
format: md
title: API 错误处理与调试建议
sidebar_position: 4
slug: /help/developers-and-api/api-error-handling
---
### 统一错误格式

```json
{ "ok": false, "code": "AUTH-1003", "message": "账号或密码不正确" }
```

- `code` 稳定，可用于程序判断与埋点；
- `message` 面向用户，可能随文案调整，**不要用于逻辑判断**；
- HTTP 状态码与错误码同时给出（如 401/403/404/429/500/503）。

### 前缀含义

| 前缀 | 业务域 | 常见场景 |
|---|---|---|
| `AUTH` | 登录与会话 | 未登录、令牌过期 |
| `USER` | 账号与资料 | 用户不存在、用户名重复 |
| `CONTENT` | 内容与评论 | 内容不存在、审核中 |
| `MEDIA` | 图片与媒体 | 格式/大小不符 |
| `SOCIAL` | 社交与收藏 | 收藏夹、私信 |
| `SEARCH` | 搜索 | 关键词为空 |
| `NOTIFY` | 通知与邮件 | 发送失败 |
| `PAY` | 粒子与助力 | 余额不足 |
| `SYS` | 系统与访问 | 限流、资源不存在、地区限制 |

完整列表：[错误码对照表](/api/error-codes)。

### 调试步骤

1. 先看 HTTP 状态码定位大类（4xx 参数/权限，5xx 服务端）；
2. 再看 `code` 精确定位；
3. 检查请求头：`Authorization`、`Content-Type`、`Accept-Language`；
4. 检查时间戳与签名（若有）是否过期；
5. 429 时按 `Retry-After` 退避，不要立刻重试。

### 重试策略

- 5xx 与网络错误：指数退避重试，最多 3 次；
- 4xx：不要重试，先修参数；
- 写操作（发布、助力）重试前先确认幂等 key，避免重复创建。
