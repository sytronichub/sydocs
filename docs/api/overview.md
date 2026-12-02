---
format: md
title: 概览
sidebar_position: 1
slug: /api/overview
---
API 开发文档 - Sytronic Hub


        首页/
        开发者/
        API 文档





                terminalSytronic Hub Developer Platform


# API 开发文档



用一套 REST API 接入 Sytronic Hub 的视频、图文、动态、评论与用户数据。这里是给开发者的快速起点：认证、分页、错误约定和常用端点。


                    REST / JSON
                    JWT Bearer
                    v1
                    HTTPS only



                Base URL
                https://api.sytronichub.com/
                打开 API 根open_in_new






            App API 根地址
            https://api.sytronichub.com/
            示例：GET https://api.sytronichub.com/app/boot/



            目录
            bolt快速开始
            key认证
            api端点
            tune通用约定
            support_agent帮助与支持



需要账号、应用或回调域名？

                进入开发者平台 →







## 快速开始



所有请求都走 HTTPS。先用账号密码换取 access token，再在请求头中携带 Bearer token。



### 1. 获取 Token

                复制curl -X POST "https://api.sytronichub.com/v1/token/" \
  -H "Content-Type: application/json" \
  -d '{"username":"your_username","password":"your_password"}'


成功时返回 access 与 refresh；access 过期后用 refresh 换新。



### 2. 发起请求

                复制curl "https://api.sytronichub.com/v1/categories/" \
  -H "Authorization: Bearer <access_token>"
                info网页端同源开发也可以使用 Django Session 登录态；第三方客户端请使用 JWT，不要把登录密码保存在客户端。


## App 客户端接口

移动端与桌面端统一使用：

```text
https://api.sytronichub.com/
```

启动握手示例：

```bash
curl "https://api.sytronichub.com/app/boot/"
```

所有 `/app/...` 接口都以这个根地址调用；不要再使用主站域名或旧 `/api/app/` 相对路径。
