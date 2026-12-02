---
format: md
title: API-Übersicht
sidebar_position: 1
slug: /api/overview
---

# API-Übersicht

Sytronic Hub bietet eine REST/JSON-API für Videos, Beiträge, Momente, Kommentare,
Danmaku, Profile und Interaktionen. Web, iOS, Android und Drittanbieter-Apps nutzen
dieselbe API.

## Grundlagen

| Punkt | Wert |
|---|---|
| Basis-URL | `https://www.sytronichub.com` |
| API-Präfix | `/api/app/` |
| Format | JSON (`Content-Type: application/json`) |
| Kodierung | UTF-8 |
| Sprache | Header `Accept-Language` (`de`, `en`, `ja`, …) |
| Authentifizierung | Session-Cookie (Web) oder `Authorization: Bearer <token>` (Apps) |
| Fehlerformat | `{"ok": false, "code": "AUTH-1003", "message": "..."}` |

## In 5 Minuten starten

### 1. Handshake

```bash
curl -s https://www.sytronichub.com/api/app/boot/ -H "Accept-Language: de"
```

### 2. Anmelden

```bash
curl -s -c cookies.txt -X POST https://www.sytronichub.com/api/app/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"account": "your_username", "password": "your_password"}'
```

### 3. Sitzung prüfen

```bash
curl -s -b cookies.txt https://www.sytronichub.com/api/app/auth/state/
```

### 4. Feed lesen

```bash
curl -s -b cookies.txt "https://www.sytronichub.com/api/app/home-feed/?page=1"
```

### 5. Liken

```bash
curl -s -b cookies.txt -X POST https://www.sytronichub.com/api/app/video/123/like/ \
  -H "X-CSRFToken: <csrftoken aus dem Cookie>" \
  -H "Content-Type: application/json" -d '{}'
```

## Schreibzugriffe und CSRF

Im Session-Modus benötigen Schreibzugriffe (POST/PUT/DELETE) `X-CSRFToken`.
Bearer-Token-Aufrufe nicht.

## Paginierung

Listen nutzen `page` (ab 1) und liefern `has_more`.

## Ratenlimits

Bei Überschreitung: HTTP 429 mit `SYS-9004`. Bitte `Retry-After` beachten.

## Fehler

Jeder Fehler hat einen stabilen `code`. Vollständige Liste:
[Fehlercode-Referenz](/api/error-codes).

## Weiterlesen

- [Authentifizierung](/api/auth)
- [Endpunkte](/api/endpoints)
- [Fehlerbehandlung](/api/errors)
- [Beispiele](/api/examples)
