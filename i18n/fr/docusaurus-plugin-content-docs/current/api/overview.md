---
format: md
title: Présentation de l'API
sidebar_position: 1
slug: /api/overview
---

# Présentation de l'API

Sytronic Hub expose une API REST/JSON pour les vidéos, publications, moments,
commentaires, danmaku, profils et interactions. Le site web, iOS, Android et les
applications tierces utilisent la même API.

## Informations de base

| Élément | Valeur |
|---|---|
| URL de base | `https://www.sytronichub.com` |
| Préfixe | `/api/app/` |
| Format | JSON (`Content-Type: application/json`) |
| Encodage | UTF-8 |
| Langue | en-tête `Accept-Language` (`fr`, `en`, `ja`, …) |
| Authentification | cookie de session (web) ou `Authorization: Bearer <token>` (applications) |
| Erreurs | `{"ok": false, "code": "AUTH-1003", "message": "..."}` |

## Démarrage en 5 minutes

### 1. Poignée de main

```bash
curl -s https://www.sytronichub.com/api/app/boot/ -H "Accept-Language: fr"
```

### 2. Connexion

```bash
curl -s -c cookies.txt -X POST https://www.sytronichub.com/api/app/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"account": "your_username", "password": "your_password"}'
```

### 3. Vérifier la session

```bash
curl -s -b cookies.txt https://www.sytronichub.com/api/app/auth/state/
```

### 4. Lire le fil

```bash
curl -s -b cookies.txt "https://www.sytronichub.com/api/app/home-feed/?page=1"
```

### 5. Aimer

```bash
curl -s -b cookies.txt -X POST https://www.sytronichub.com/api/app/video/123/like/ \
  -H "X-CSRFToken: <csrftoken du cookie>" \
  -H "Content-Type: application/json" -d '{}'
```

## Écritures et CSRF

En mode session, les écritures (POST/PUT/DELETE) exigent `X-CSRFToken`.
Les appels avec jeton Bearer n'en ont pas besoin.

## Pagination

Les listes prennent `page` (à partir de 1) et renvoient `has_more`.

## Limites de débit

Au-delà de la limite : HTTP 429 et `SYS-9004`. Respectez `Retry-After`.

## Erreurs

Chaque erreur porte un `code` stable. Liste complète :
[référence des codes d'erreur](/api/error-codes).

## À suivre

- [Authentification](/api/auth)
- [Points d'entrée](/api/endpoints)
- [Gestion des erreurs](/api/errors)
- [Exemples](/api/examples)
