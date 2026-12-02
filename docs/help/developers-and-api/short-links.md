---
format: md
title: 短链服务与域名登记
sidebar_position: 3
slug: /help/developers-and-api/short-links
---
### 为什么要登记域名

短链会做跳转，为防止被滥用做钓鱼跳板，跳转目标域名需要先登记并通过审核。

### 登记流程

1. 开发者控制台 → 短链 → 域名登记；
2. 填写域名（如 `example.com`），说明用途；
3. 审核通过后该域名下的链接才能创建短链。

### 创建与使用

```bash
curl -X POST https://www.sytronichub.com/api/shortlink/ \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"url":"https://example.com/post/1"}'
```

返回 `{"ok": true, "short_url": "https://sy.hub/abc123"}`。

### 报错

| 错误码 | 含义 | 处理 |
|---|---|---|
| `SYS-9007` | 域名未登记、审核未通过或已停用 | 先在控制台登记域名 |
| `SYS-9008` | 短链不存在或已失效 | 检查短码，或重新创建 |
| `SYS-9009` | 目标地址不合规，或指向短链服务自身 | 换成合法目标地址 |
| `SYS-9004` | 操作过于频繁 | 降低创建频率 |

### 统计

控制台可查看每个短链的点击量、来源、地区分布；数据按天聚合，保留期以控制台说明为准。
