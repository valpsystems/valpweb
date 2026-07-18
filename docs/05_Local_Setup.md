# Local Development Setup

**Project Name:** VALP SYSTEMS

**Document Version:** 1.0

**Status:** Approved

**Last Updated:** July 2026

---

# Purpose

This document describes how to set up the VALP SYSTEMS development environment.

Following this guide ensures all developers use a consistent local environment.

---

# Development Environment

Operating System

- Windows 11 Professional (Recommended)

Future Support

- Ubuntu 24.04 LTS
- Amazon Linux 2023

Development IDE

- Visual Studio Code

---

# Minimum Hardware Requirements

CPU

- Intel Core i5 (10th Generation or higher)
- AMD Ryzen 5 or higher

Memory

- Minimum: 16 GB RAM
- Recommended: 32 GB RAM

Storage

- Minimum: 100 GB Free SSD
- Recommended: 250 GB SSD

Internet

- Stable Broadband Connection

---

# Software Requirements

## Visual Studio Code

Purpose

Primary IDE for development.

Recommended Version

Latest Stable

---

## Git

Purpose

Version Control

Verify

```
git --version
```

---

## GitHub Account

Purpose

Source Code Repository

Repository

```
VALP-SYSTEMS
```

---

## Node.js

Purpose

Frontend Development

Recommended Version

Node.js 22 LTS

Verify

```
node -v

npm -v
```

---

## Python

Purpose

Backend Development

Recommended Version

Python 3.12+

Verify

```
python --version

pip --version
```

---

## PostgreSQL

Purpose

Primary Database

Recommended Version

PostgreSQL 16+

Verify

```
psql --version
```

---

## pgAdmin

Purpose

Database Administration

---

## Postman

Purpose

API Testing

Alternative

Bruno

---

# Recommended VS Code Extensions

Development

- Python
- Pylance
- Black Formatter
- Ruff

Frontend

- ESLint
- Prettier
- Tailwind CSS IntelliSense

Git

- GitLens
- GitHub Pull Requests

Database

- PostgreSQL

Utilities

- Docker
- Thunder Client
- Markdown All in One

AI

- GitHub Copilot
- Codex (if available)

---

# Project Structure

```
VALP-SYSTEMS

frontend/

backend/

database/

docker/

docs/

scripts/

tests/

infrastructure/

assets/

.github/

README.md
```

---

# Clone Repository

```
git clone https://github.com/<username>/VALP-SYSTEMS.git

cd VALP-SYSTEMS
```

---

# Frontend Setup

Navigate

```
cd frontend
```

Create Application

```
npx create-next-app@latest .
```

Install Packages

```
npm install

npm install axios

npm install framer-motion

npm install react-hook-form

npm install zod

npm install lucide-react

npm install tailwindcss

npx shadcn@latest init
```

Run

```
npm run dev
```

Frontend URL

```
http://localhost:3000
```

---

# Backend Setup

Navigate

```
cd backend
```

Create Virtual Environment

```
python -m venv .venv
```

Activate

PowerShell

```
.venv\Scripts\Activate.ps1
```

Install Packages

```
pip install fastapi

pip install uvicorn

pip install sqlalchemy

pip install alembic

pip install psycopg2-binary

pip install pydantic

pip install python-dotenv

pip install httpx
```

Run

```
uvicorn app.main:app --reload
```

Backend URL

```
http://localhost:8000
```

Swagger

```
http://localhost:8000/docs
```

ReDoc

```
http://localhost:8000/redoc
```

---

# Database Setup

Create Database

```
valpsystems
```

Create User

```
valp_admin
```

Grant Privileges

Create Connection

Host

```
localhost
```

Port

```
5432
```

Database

```
valpsystems
```

---

# Environment Variables

Frontend

```
frontend/.env.local
```

Example

```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

Backend

```
backend/.env
```

Example

```
DATABASE_URL=postgresql://valp_admin:<password>@localhost:5432/valpsystems

SECRET_KEY=<replace-with-secure-secret>

ENVIRONMENT=development
```

> **Important:** Never commit real passwords or secrets to Git. Use placeholder values in `.env.example` files.

---

# Running the Project

Start PostgreSQL

↓

Run Backend

```
uvicorn app.main:app --reload
```

↓

Run Frontend

```
npm run dev
```

↓

Open Browser

```
http://localhost:3000
```

---

# Local URLs

| Service | URL |
|---------|-------------------------------|
| Frontend | http://localhost:3000 |
| Backend | http://localhost:8000 |
| Swagger | http://localhost:8000/docs |
| ReDoc | http://localhost:8000/redoc |
| PostgreSQL | localhost:5432 |

---

# Verify Installation

Frontend

```
npm run dev
```

Backend

```
uvicorn app.main:app --reload
```

Database

```
psql -U valp_admin -d valpsystems
```

Git

```
git status
```

---

# Local Development Workflow

```
Pull Latest Code

↓

Create Feature Branch

↓

Develop

↓

Test

↓

Commit

↓

Push

↓

Create Pull Request
```

---

# Common Commands

Frontend

```
npm install

npm run dev

npm run build
```

Backend

```
pip install -r requirements.txt

uvicorn app.main:app --reload
```

Git

```
git status

git add .

git commit -m "message"

git push
```

---

# Best Practices

- Use feature branches.
- Keep `.env` files out of source control.
- Test changes before committing.
- Write meaningful commit messages.
- Update documentation when making architectural changes.
- Format code consistently.

---

# Troubleshooting

## Port Already in Use

Check which process is using the port.

Choose another port or stop the existing process.

---

## Python Not Found

Ensure Python is installed and added to the system PATH.

---

## Database Connection Failed

Verify:

- PostgreSQL service is running.
- Database exists.
- Username and password are correct.
- Firewall is not blocking local connections.

---

## Node Modules Missing

Run

```
npm install
```

---

# Revision History

| Version | Date | Description |
|----------|------|-------------|
| 1.0 | July 2026 | Initial Local Development Setup |