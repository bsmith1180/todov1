# API Specification

Base URL: /api

Authentication: JWT Bearer token

---

## POST /api/auth/register

Request:
{
  "email": "string",
  "password": "string"
}

Response:
{
  "access_token": "string",
  "token_type": "bearer"
}

---

## POST /api/auth/login

Request:
{
  "email": "string",
  "password": "string"
}

Response:
{
  "access_token": "string",
  "token_type": "bearer"
}

---

## GET /api/todos

Headers:
Authorization: Bearer <token>

Response:
[
  {
    "id": number,
    "title": "string",
    "description": "string | null",
    "completed": boolean,
    "created_at": string
  }
]

---

## POST /api/todos

Request:
{
  "title": "string",
  "description": "string | null"
}

---

## PATCH /api/todos/{id}

Request:
{
  "title": "string | optional",
  "description": "string | optional",
  "completed": boolean | optional
}

---

## DELETE /api/todos/{id}
