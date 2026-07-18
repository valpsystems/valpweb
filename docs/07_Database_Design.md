# Database Design

**Project Name:** VALP SYSTEMS

**Document Version:** 1.0

**Status:** Approved

**Database Version:** PostgreSQL 16+

**Last Updated:** July 2026

---

# Purpose

This document defines the database architecture for the VALP SYSTEMS platform.

The database is designed to support the initial company website while allowing future expansion into customer portals, AI services, SaaS products, analytics, and business applications.

---

# Database Technology

Database Engine

- PostgreSQL 16+

Administration Tool

- pgAdmin 4

ORM

- SQLAlchemy

Migration Tool

- Alembic

---

# Design Principles

The database follows these principles:

- Normalized schema
- ACID compliance
- Referential integrity
- Scalability
- Performance
- Security
- Maintainability

---

# Database Name

```
valpsystems
```

---

# Schema

Initial Schema

```
public
```

Future Schemas

```
admin
identity
analytics
audit
ai
```

---

# Entity Relationship Overview

```
Contact
    │
    ├── Contact Messages

Blog
    │
    ├── Categories

Career
    │
    ├── Job Applications

Newsletter
```

---

# Table: contacts

Purpose

Stores contact requests submitted through the website.

Columns

| Column | Type | Nullable | Description |
|---------|------|----------|-------------|
| id | UUID | No | Primary Key |
| full_name | VARCHAR(100) | No | Full Name |
| email | VARCHAR(255) | No | Email Address |
| phone | VARCHAR(20) | Yes | Contact Number |
| company | VARCHAR(255) | Yes | Company Name |
| subject | VARCHAR(200) | No | Subject |
| message | TEXT | No | Contact Message |
| created_at | TIMESTAMP | No | Record Creation Date |
| updated_at | TIMESTAMP | No | Last Update |

---

# Table: services

Purpose

Stores company service offerings.

Columns

| Column | Type |
|---------|------|
| id | UUID |
| service_name | VARCHAR(150) |
| description | TEXT |
| display_order | INTEGER |
| active | BOOLEAN |
| created_at | TIMESTAMP |

---

# Table: blogs

Purpose

Stores blog articles.

Columns

| Column | Type |
|---------|------|
| id | UUID |
| title | VARCHAR(255) |
| slug | VARCHAR(255) |
| summary | TEXT |
| content | TEXT |
| author | VARCHAR(100) |
| published | BOOLEAN |
| published_at | TIMESTAMP |
| created_at | TIMESTAMP |

---

# Table: careers

Purpose

Stores job openings.

Columns

| Column | Type |
|---------|------|
| id | UUID |
| title | VARCHAR(150) |
| location | VARCHAR(100) |
| employment_type | VARCHAR(50) |
| description | TEXT |
| active | BOOLEAN |
| created_at | TIMESTAMP |

---

# Table: newsletter

Purpose

Stores newsletter subscriptions.

Columns

| Column | Type |
|---------|------|
| id | UUID |
| email | VARCHAR(255) |
| subscribed_at | TIMESTAMP |

---

# Relationships

Current Version

```
Independent Tables

Contacts

Services

Blogs

Careers

Newsletter
```

Future

```
Users
    │
    ├── Roles
    │
    ├── Permissions
    │
    ├── Audit Logs
    │
    ├── AI Conversations
    │
    └── Customer Projects
```

---

# Naming Standards

Tables

snake_case

Example

```
contact_messages
```

Columns

snake_case

Example

```
created_at
updated_at
full_name
```

Primary Keys

```
id
```

Foreign Keys

```
user_id
service_id
career_id
```

---

# Primary Key Strategy

UUID

Reason

- Globally unique
- Better for distributed systems
- Safer than sequential IDs for public APIs

---

# Index Strategy

Create indexes on:

```
email

created_at

published

slug

active
```

---

# Constraints

Email

Unique

Not Null

---

Slug

Unique

---

Created Date

Default

CURRENT_TIMESTAMP

---

# Soft Delete Strategy

Future

Instead of deleting records:

```
deleted_at TIMESTAMP
```

Advantages

- Audit history
- Recovery
- Reporting

---

# Audit Fields

Each business table should include:

```
created_at

updated_at

created_by (future)

updated_by (future)
```

---

# Security

The database should:

- Restrict direct public access.
- Use least-privilege database users.
- Encrypt backups.
- Use parameterized SQL through SQLAlchemy.
- Store secrets outside source code.

---

# Backup Strategy

Development

Manual backup

Production

Daily automated backups

Future

Point-in-Time Recovery (PITR)

---

# Future Tables

```
users

roles

permissions

user_roles

projects

project_documents

clients

tickets

notifications

audit_logs

chat_sessions

chat_messages

ai_embeddings
```

---

# Performance Considerations

- Use indexes for search columns.
- Avoid SELECT * in application code.
- Paginate large result sets.
- Archive old audit data when necessary.
- Monitor slow queries.

---

# Migration Strategy

Migration Tool

Alembic

Migration Naming Example

```
001_initial_schema

002_add_blog_table

003_add_newsletter_table
```

---

# Development Workflow

```
Create Model

↓

Generate Migration

↓

Review Migration

↓

Apply Migration

↓

Test

↓

Commit
```

---

# Future AI Support

PostgreSQL will later support:

- pgvector
- Embedding storage
- Semantic search
- Retrieval-Augmented Generation (RAG)
- AI conversation history

---

# Database Growth Strategy

Version 1

Company Website

↓

Version 2

Admin Portal

↓

Version 3

Customer Portal

↓

Version 4

Knowledge Base

↓

Version 5

AI Platform

↓

Version 6

Enterprise SaaS

---

# Revision History

| Version | Date | Description |
|----------|------|-------------|
| 1.0 | July 2026 | Initial Database Design |