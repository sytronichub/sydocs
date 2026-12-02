---
format: md
title: API 문서 개요
sidebar_position: 1
slug: /api/overview
---

# API 문서 개요

Sytronic Hub는 동영상, 게시물, 모먼트, 댓글, 탄막, 사용자 데이터와 상호작용을 위한
REST/JSON API를 제공합니다. 웹, iOS, Android, 서드파티 앱이 모두 같은 API를 사용합니다.

## 기본 정보

| 항목 | 값 |
|---|---|
| 기본 URL | `https://www.sytronichub.com` |
| API 접두사 | `/api/app/` |
| 형식 | JSON (`Content-Type: application/json`) |
| 인코딩 | UTF-8 |
| 언어 | `Accept-Language` 헤더 (`ko`, `en`, `ja` 등) |
| 인증 | 세션 쿠키(웹) 또는 `Authorization: Bearer <token>`(앱) |
| 오류 형식 | `{"ok": false, "code": "AUTH-1003", "message": "..."}` |

## 5분 빠른 시작

### 1. 핸드셰이크

```bash
curl -s https://www.sytronichub.com/api/app/boot/ -H "Accept-Language: ko"
```

### 2. 로그인

```bash
curl -s -c cookies.txt -X POST https://www.sytronichub.com/api/app/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"account": "your_username", "password": "your_password"}'
```

### 3. 세션 확인

```bash
curl -s -b cookies.txt https://www.sytronichub.com/api/app/auth/state/
```

### 4. 피드 읽기

```bash
curl -s -b cookies.txt "https://www.sytronichub.com/api/app/home-feed/?page=1"
```

### 5. 좋아요

```bash
curl -s -b cookies.txt -X POST https://www.sytronichub.com/api/app/video/123/like/ \
  -H "X-CSRFToken: <cookie 의 csrftoken>" \
  -H "Content-Type: application/json" -d '{}'
```

## 쓰기와 CSRF

세션 모드의 쓰기(POST/PUT/DELETE)에는 `X-CSRFToken`이 필요합니다. Bearer 토큰은 필요 없습니다.

## 페이지네이션

목록 API는 `page`(1부터)를 받고 `has_more`를 반환합니다.

## 요청 제한

초과하면 HTTP 429와 `SYS-9004`가 반환됩니다. `Retry-After`에 따라 대기하세요.

## 오류

모든 오류에는 안정적인 `code`가 있습니다. 전체 목록은
[오류 코드 표](/api/error-codes)를 참고하세요.

## 다음 문서

- [인증과 권한](/api/auth)
- [엔드포인트](/api/endpoints)
- [오류 처리](/api/errors)
- [호출 예제](/api/examples)
