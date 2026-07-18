# Postman Testing Guide

## Purpose

Use this guide after starting the backend to validate the VALP SYSTEMS API manually through Postman.

## Tools To Install

- Postman Desktop App
- Python 3.12+
- PostgreSQL 16+ and pgAdmin 4
- Node.js 22 LTS
- Visual Studio Code
- Git

Recommended API alternatives:

- Bruno
- Thunder Client VS Code extension

Recommended security/performance tools after development:

- OWASP ZAP
- k6
- npm audit
- pip-audit
- GitHub CodeQL

## Start Backend

```powershell
cd D:\VALP_SYSTEMS\backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Backend URL:

```text
http://localhost:8000
```

Swagger:

```text
http://localhost:8000/docs
```

## Postman Environment

Create an environment named `VALP Local`.

Variables:

| Variable | Initial Value |
| --- | --- |
| base_url | http://localhost:8000 |
| access_token | leave empty |
| refresh_token | leave empty |

For protected future APIs, add this header:

```text
Authorization: Bearer {{access_token}}
```

## Test Order

Run requests in this order:

1. Health
2. Public Home
3. Public Services
4. Submit Contact
5. Admin Dashboard
6. Register
7. Login
8. Refresh Token
9. Blog Create
10. Blog List

## Requests

### Health

Method:

```text
GET
```

URL:

```text
{{base_url}}/health
```

Expected:

```json
{
  "status": "ok"
}
```

### Public Home

```text
GET {{base_url}}/api/v1/home
```

Expected status:

```text
200 OK
```

### Public Services

```text
GET {{base_url}}/api/v1/services
```

Expected status:

```text
200 OK
```

### Submit Contact

```text
POST {{base_url}}/api/v1/contact
```

Headers:

```text
Content-Type: application/json
```

Body:

```json
{
  "name": "John Doe",
  "company": "ABC Ltd",
  "email": "john@example.com",
  "phone": "9999999999",
  "subject": "Consultation",
  "message": "Need DevOps and cloud consultation for our platform."
}
```

Expected status:

```text
201 Created
```

### Admin Dashboard

```text
GET {{base_url}}/api/v1/admin/dashboard
```

Expected:

- Contact count increases after submitting the contact form.
- Recent contacts include the submitted request.

### Register

```text
POST {{base_url}}/api/v1/auth/register
```

Body:

```json
{
  "full_name": "Admin User",
  "email": "admin@valpsystems.com",
  "password": "StrongPass123",
  "role": "admin"
}
```

Expected:

- `201 Created` for first run.
- `409 Conflict` if the email already exists.

### Login

```text
POST {{base_url}}/api/v1/auth/login
```

Body:

```json
{
  "email": "admin@valpsystems.com",
  "password": "StrongPass123",
  "remember_me": true
}
```

Expected:

- `access_token`
- `refresh_token`
- `user`

In Postman, save tokens from the response into environment variables:

```javascript
const body = pm.response.json();
pm.environment.set("access_token", body.access_token);
pm.environment.set("refresh_token", body.refresh_token);
```

### Refresh Token

```text
POST {{base_url}}/api/v1/auth/refresh
```

Body:

```json
{
  "refresh_token": "{{refresh_token}}"
}
```

Expected:

- New `access_token`
- New `refresh_token`

### Create Blog

```text
POST {{base_url}}/api/v1/blogs
```

Body:

```json
{
  "title": "Cloud Landing Zone Basics",
  "slug": "cloud-landing-zone-basics",
  "summary": "A short introduction to cloud landing zones.",
  "content": "A landing zone gives cloud teams a secure, repeatable foundation for workloads.",
  "author": "VALP SYSTEMS",
  "published": true
}
```

Expected:

```text
201 Created
```

### List Blogs

```text
GET {{base_url}}/api/v1/blogs
```

Expected:

```text
200 OK
```

## Validation Checklist

- Invalid email returns `422`.
- Short password during register returns `422`.
- Duplicate register email returns `409`.
- Wrong login password returns `401`.
- Contact submission appears in admin dashboard.
- Swagger loads at `/docs`.
- ReDoc loads at `/redoc`.
