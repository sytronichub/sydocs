---
format: md
title: 调用示例
sidebar_position: 5
slug: /api/examples
---

# 调用示例

下面是一条完整链路：握手 → 登录 → 读流 → 互动 → 发布（选做）。
示例用 `curl`，其它语言把同样的请求头与 JSON 体照搬即可。

## 0. 准备

```bash
BASE="https://www.sytronichub.com"
JAR="cookies.txt"
```

## 1. 握手

```bash
curl -s "$BASE/api/app/boot/" -H "Accept-Language: zh-Hans" | jq .
```

返回里有接口路径表与账号站点地址，客户端据此拼接后续 URL。

## 2. 登录

```bash
curl -s -c "$JAR" -X POST "$BASE/api/app/auth/login/" \
  -H "Content-Type: application/json" \
  -H "Accept-Language: zh-Hans" \
  -d '{"account":"your_username","password":"your_password"}' | jq .
```

登录后 `cookies.txt` 里会有 `sessionid` 与 `csrftoken`。

```bash
CSRF=$(awk '$6=="csrftoken"{print $7}' "$JAR")
```

## 3. 确认登录态

```bash
curl -s -b "$JAR" "$BASE/api/app/auth/state/" | jq '.user.username'
```

## 4. 读信息流

```bash
curl -s -b "$JAR" "$BASE/api/app/home-feed/?page=1" | jq .
```

翻页：

```bash
for p in 1 2 3; do
  curl -s -b "$JAR" "$BASE/api/app/home-feed/?page=$p" | jq .
done
```

## 5. 点赞与收藏

```bash
VIDEO=123

curl -s -b "$JAR" -X POST "$BASE/api/app/video/$VIDEO/like/" \
  -H "X-CSRFToken: $CSRF" -H "Content-Type: application/json" -d '{}' | jq .

curl -s -b "$JAR" -X POST "$BASE/api/app/video/$VIDEO/favorite/" \
  -H "X-CSRFToken: $CSRF" -H "Content-Type: application/json" -d '{}' | jq .
```

返回里的 `count` / `state` 可以直接用来更新 UI。

## 6. 发评论

```bash
curl -s -b "$JAR" -X POST "$BASE/api/app/video/$VIDEO/comment/" \
  -H "X-CSRFToken: $CSRF" -H "Content-Type: application/json" \
  -d '{"content":"支持一下"}' | jq .
```

## 7. 关注用户

```bash
curl -s -b "$JAR" -X POST "$BASE/api/app/user/456/follow/" \
  -H "X-CSRFToken: $CSRF" -H "Content-Type: application/json" -d '{}' | jq .
```

## 8. 发布视频（直传）

### 8.1 签名

```bash
SHA=$(sha256sum clip.mp4 | cut -d' ' -f1)

curl -s -b "$JAR" -X POST "$BASE/api/app/publish/presign/" \
  -H "X-CSRFToken: $CSRF" -H "Content-Type: application/json" \
  -d "{\"filename\":\"clip.mp4\",\"sha256\":\"$SHA\",\"kind\":\"video\"}" | jq .
```

得到 `upload_url` 与 `r2_key`。

### 8.2 直传

```bash
curl -s -X PUT "<upload_url>" \
  -H "Content-Type: video/mp4" \
  --upload-file clip.mp4
```

### 8.3 建稿

```bash
curl -s -b "$JAR" -X POST "$BASE/api/app/publish/video/" \
  -H "X-CSRFToken: $CSRF" -H "Content-Type: application/json" \
  -d '{
    "r2_key": "<r2_key>",
    "title": "我的第一条视频",
    "description": "测试发布",
    "visibility": "public"
  }' | jq .
```

建稿后状态为待审（`pending`），审核通过后进入推荐。想先存草稿就加 `"is_draft": true`。

## 9. 处理错误

```bash
resp=$(curl -s -b "$JAR" -X POST "$BASE/api/app/video/$VIDEO/like/" \
  -H "X-CSRFToken: $CSRF" -H "Content-Type: application/json" -d '{}')

echo "$resp" | jq -r 'if .ok then "ok" else "\(.code): \(.message)" end'
```

| 建议 | 说明 |
|---|---|
| 用 `code` 判断 | `message` 会随语言/文案变化 |
| 429 退避 | 读 `Retry-After`，指数退避重试 |
| 4xx 不重试 | 先修参数或权限 |
| 写操作幂等 | 发布用同一个 `r2_key`，避免重复建稿 |

错误码全表：[错误码对照表](/api/error-codes)。
