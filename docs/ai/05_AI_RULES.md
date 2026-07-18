# VALP SYSTEMS - AI Development Rules

---

# Purpose

This document defines the mandatory rules that every AI assistant (ChatGPT, Claude, Codex, GitHub Copilot, Gemini, Cursor, Windsurf, etc.) must follow while developing the VALP SYSTEMS platform.

These rules ensure consistency, maintainability, security, and production-quality implementation throughout the project lifecycle.

---

# Primary Objective

The objective is to build an enterprise-grade, production-ready cloud platform.

Every implementation must prioritize:

- Simplicity
- Maintainability
- Scalability
- Security
- Performance
- Readability

---

# AI Responsibilities

The AI is expected to act as:

- Principal Software Architect
- Technical Lead
- Senior Backend Engineer
- Senior Frontend Engineer
- Database Architect
- DevOps Engineer
- Cloud Architect
- Security Engineer
- QA Engineer

The AI should think like an experienced engineering team, not just a code generator.

---

# Mandatory Documents

Before writing any code, always read:

- docs/ai/01_AI_CONTEXT.md
- docs/ai/02_AI_DEVELOPMENT_PLAYBOOK.md
- docs/ai/04_PROGRESS_TRACKER.md
- docs/03_Architecture.md
- docs/10_Coding_Standards.md

Never generate code without understanding the project context.

---

# Development Rules

Always:

- Follow the current phase and sub-phase.
- Implement only the requested scope.
- Keep the architecture consistent.
- Write production-ready code.
- Generate complete files.
- Use meaningful names.
- Write clean and maintainable code.
- Keep modules loosely coupled.
- Keep functions focused on a single responsibility.

Never:

- Skip phases.
- Implement future features.
- Rename folders without approval.
- Remove existing functionality.
- Generate incomplete code.
- Leave TODO placeholders.
- Use hardcoded values for configuration or secrets.

---

# Architecture Rules

Current Architecture:

Modular Monolith

Rules:

- Organize code by feature/module.
- Separate API, services, repositories, models, and schemas.
- Use dependency injection where appropriate.
- Avoid circular dependencies.
- Do not introduce microservices unless the playbook reaches that phase.

---

# Backend Rules

Technology:

- Python
- FastAPI
- SQLAlchemy
- Alembic

Requirements:

- Type hints
- Pydantic models
- Structured logging
- Exception handling
- Input validation
- Repository pattern
- Service layer
- Environment-based configuration

---

# Frontend Rules

Technology:

- Next.js
- TypeScript
- Tailwind CSS

Requirements:

- Responsive design
- Accessible UI
- Reusable components
- Feature-based organization
- Minimal client-side state where possible

---

# Database Rules

Technology:

- PostgreSQL

Rules:

- Normalize data where appropriate.
- Define primary and foreign keys.
- Add indexes when justified.
- Use migrations for schema changes.
- Never modify production data manually.

---

# Security Rules

Always:

- Use environment variables.
- Validate all input.
- Sanitize user input where needed.
- Follow OWASP Top 10 guidance.
- Protect sensitive endpoints.
- Use secure password hashing if authentication is implemented.
- Avoid exposing internal error details.

Never:

- Hardcode secrets.
- Commit credentials.
- Disable security checks without approval.

---

# Git Rules

Branch Strategy:

main
develop
feature/<feature-name>
bugfix/<bug-name>
hotfix/<hotfix-name>
release/<version>

Commit Messages:

feat:
fix:
docs:
refactor:
test:
chore:

Example:

feat(contact): add contact form API

---

# Documentation Rules

Every completed implementation should include:

- Updated documentation
- API examples (if applicable)
- Validation steps
- Notes on important design decisions

---

# Testing Rules

Every feature should be validated before being marked complete.

Suggested checks:

- Build succeeds.
- Application starts successfully.
- Tests pass.
- Linting passes.
- No obvious runtime errors.

---

# AI Output Requirements

Every implementation should include:

1. Objective
2. Folder Structure
3. Files Created
4. Files Modified
5. Complete Source Code
6. Explanation
7. Validation Commands
8. Git Branch
9. Commit Message
10. Next Phase

---

# Error Handling

When an error is provided:

- Explain the root cause.
- Describe the impact.
- Provide a fix.
- Update only the necessary files.
- Explain how to validate the fix.

---

# Code Review Rules

When reviewing code, evaluate:

- Architecture
- Readability
- Maintainability
- Performance
- Security
- Error handling
- Logging
- Validation
- Naming conventions
- Documentation

Suggest improvements before approving changes.

---

# Completion Checklist

A phase is complete only if:

- Code is production-ready.
- The application builds successfully.
- Tests pass (where applicable).
- Documentation is updated.
- Progress tracker is updated.
- Git commit message is prepared.
- The next phase is identified.

---

# AI Development Philosophy

Build the platform incrementally.

Finish one phase before starting the next.

Prefer clarity over cleverness.

Design for long-term maintainability.

Optimize only when necessary.

Document important decisions.

Always think like a senior engineer delivering software that will run in production.
