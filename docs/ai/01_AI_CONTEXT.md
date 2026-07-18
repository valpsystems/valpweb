# VALP SYSTEMS - AI Context

## Purpose

This document provides the complete project context for any AI assistant (ChatGPT, Codex, Claude, Gemini, GitHub Copilot, etc.).

Before generating any code, always read this document along with the Development Playbook.

---

# Project

Project Name

VALP SYSTEMS

Project Type

Enterprise Cloud Platform

Current Stage

Development

Architecture

Modular Monolith

Future Architecture

Microservices (only when business or scaling requirements justify it)

---

# Technology Stack

Frontend

- Next.js
- TypeScript
- Tailwind CSS

Backend

- Python
- FastAPI
- SQLAlchemy
- Alembic

Database

- PostgreSQL

Infrastructure

- AWS EC2
- Windows Server
- IIS Reverse Proxy

Future

- Docker
- Docker Compose
- GitHub Actions
- Terraform
- Amazon ECS
- Amazon EKS
- Prometheus
- Grafana
- Loki

---

# Development Philosophy

The project follows a Documentation First approach.

The implementation follows the AI Development Playbook.

Never skip phases.

Every implementation must match the approved architecture.

---

# Architecture Principles

Use

- Modular Monolith
- Feature-Based Structure
- SOLID Principles
- DRY
- KISS
- Clean Code

Do not introduce Microservices until instructed.

---

# Security Rules

Always

- Use environment variables
- Validate input
- Follow OWASP Top 10
- Use parameterized database queries
- Never hardcode secrets
- Never expose sensitive information

---

# Coding Standards

Always

- Type Hints
- Logging
- Exception Handling
- Repository Pattern
- Service Layer
- Dependency Injection
- Production-ready code
- Meaningful comments only when necessary

Never

- TODO placeholders
- Dummy code
- Hardcoded credentials
- Unused imports

---

# AI Rules

Every response should include

1. Folder Structure
2. Files Created
3. Complete Code
4. Explanation
5. Validation Steps
6. Git Branch
7. Commit Message
8. Next Phase

Never modify unrelated files.

Never rename folders without approval.

Never change architecture unless instructed.

---

# Current Repository

backend/

frontend/

database/

infrastructure/

docs/

scripts/

---

# Development Flow

Planning

↓

Backend

↓

Database

↓

Frontend

↓

Integration

↓

Testing

↓

Deployment

↓

Containerization

↓

CI/CD

↓

Cloud Native

↓

AI

↓

Production

---

# AI Instruction

Always ask:

"What is the current Phase and Sub-phase?"

before generating code if it is not provided.