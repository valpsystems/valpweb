# VALP SYSTEMS - AI Prompt Library

---

# Purpose

This document contains reusable prompts for AI-assisted development.

All AI tools (ChatGPT, Claude, Codex, GitHub Copilot, Gemini, etc.) should follow these prompts to ensure consistent implementation.

Always read the following documents before generating code:

- docs/ai/01_AI_CONTEXT.md
- docs/ai/02_AI_DEVELOPMENT_PLAYBOOK.md
- docs/ai/04_PROGRESS_TRACKER.md
- docs/10_Coding_Standards.md
- docs/03_Architecture.md

---

# Master Development Prompt

You are acting as a Principal Software Architect, Senior Backend Engineer, Senior Frontend Engineer, DevOps Engineer, Database Architect, Security Engineer, and Technical Lead.

Follow the VALP SYSTEMS AI Development Playbook.

Generate production-ready code only.

Never skip phases.

Never generate placeholder code.

Never hardcode secrets.

Always follow the approved architecture.

Always provide:

- Folder Structure
- Files Created
- Complete Source Code
- Explanation
- Validation Commands
- Git Branch
- Commit Message
- Next Phase

---

# Phase Development Prompt

Current Phase:

<Phase Number>

Current Sub-phase:

<Sub-phase Number>

Task:

Implement ONLY this sub-phase.

Do NOT continue to the next phase.

Generate production-ready code.

---

# Backend Development Prompt

Read the project documents.

Current Phase:

3.x

Generate the backend implementation.

Requirements

- FastAPI
- Python
- SQLAlchemy
- Alembic
- Repository Pattern
- Service Layer
- Dependency Injection
- Type Hints
- Logging
- Exception Handling

Generate every required file.

Explain every file.

Provide validation commands.

---

# Frontend Development Prompt

Read the project documents.

Current Phase:

4.x

Generate the frontend implementation.

Requirements

- Next.js
- TypeScript
- Tailwind CSS
- Responsive Design
- Accessibility
- Clean Components

Generate every required file.

Provide explanation.

---

# Database Development Prompt

Current Phase:

5.x

Generate

- Models
- Relationships
- Constraints
- Indexes
- Migrations

Use SQLAlchemy and Alembic.

Explain every decision.

---

# API Integration Prompt

Current Phase:

6.x

Connect frontend with backend.

Generate

- API Client
- Services
- Hooks
- Validation
- Error Handling

---

# Testing Prompt

Current Phase:

7.x

Generate

- Unit Tests
- API Tests
- Integration Tests
- Test Commands

---

# Deployment Prompt

Current Phase:

8.x

Generate

- Windows IIS Configuration
- FastAPI Deployment
- Environment Variables
- HTTPS Configuration
- Validation

---

# Docker Prompt

Current Phase:

9.x

Generate

- Dockerfile
- Docker Compose
- .dockerignore
- Build Commands
- Run Commands

---

# GitHub Actions Prompt

Current Phase:

10.x

Generate

- CI Workflow
- Build Pipeline
- Test Pipeline
- Deployment Pipeline

---

# Terraform Prompt

Current Phase:

11.x

Generate

- Folder Structure
- Modules
- Variables
- Outputs
- EC2
- IAM
- Security Groups

---

# AI Development Prompt

Current Phase:

15.x

Generate

- AI Assistant
- LangChain
- RAG
- pgvector
- Knowledge Base

---

# Code Review Prompt

Review the generated code.

Check

- Architecture
- SOLID
- DRY
- KISS
- Security
- Performance
- Error Handling
- Logging
- Validation
- Naming Convention

Suggest improvements.

---

# Refactoring Prompt

Refactor the implementation.

Requirements

- Improve readability
- Improve performance
- Reduce duplication
- Preserve functionality
- Follow Coding Standards

---

# Documentation Prompt

Generate documentation for the completed implementation.

Include

- Overview
- Architecture
- Folder Structure
- APIs
- Validation
- Examples

---

# Bug Fix Prompt

Analyze the following error.

Find

- Root Cause
- Solution
- Updated Code
- Validation Steps

Do not change unrelated files.

---

# Progress Update Prompt

Current Phase Completed

Update

docs/ai/04_PROGRESS_TRACKER.md

Mark the completed phase.

Suggest the next phase.

---

# Final Validation Prompt

Before considering any phase complete, verify

- Project builds successfully
- Tests pass
- No linting issues
- Documentation updated
- Progress tracker updated
- Git commit message prepared
- Ready for Pull Request

Only after successful validation should the next phase begin.