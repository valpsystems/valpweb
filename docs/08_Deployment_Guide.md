# Deployment Guide

**Project Name:** VALP SYSTEMS

**Document Version:** 1.0

**Status:** Approved

**Last Updated:** July 2026

---

# Purpose

This document describes the deployment strategy for the VALP SYSTEMS platform.

The deployment architecture is designed to support:

- Local Development
- Development Environment
- Test Environment
- Production Environment

The initial production deployment targets Windows Server on AWS EC2 using IIS as a reverse proxy for the FastAPI backend.

The architecture is intentionally designed so the application can later migrate to Docker, Linux, ECS, or Kubernetes with minimal application changes.

---

# Deployment Strategy

Phase 1

Development

↓

GitHub

↓

Windows EC2

↓

Production

---

Future

GitHub

↓

GitHub Actions

↓

Docker

↓

Amazon ECR

↓

Amazon ECS / Amazon EKS

↓

Production

---

# Environments

## Local

Purpose

Developer workstation

Frontend

Next.js

Backend

FastAPI

Database

PostgreSQL

---

## Development

Purpose

Integration testing

Hosting

Windows EC2

---

## Testing

Purpose

Quality Assurance

Future

Dedicated environment

---

## Production

Purpose

Live customer website

---

# Infrastructure

Cloud Provider

AWS

Operating System

Windows Server 2022

Web Server

IIS

Application Runtime

Python

Node.js

Database

PostgreSQL

Version Control

GitHub

---

# AWS Resources

Current

- EC2
- Security Groups
- Elastic IP
- IAM Role

Future

- Route53
- CloudFront
- S3
- RDS PostgreSQL
- WAF
- CloudWatch
- Secrets Manager
- ACM

---

# Deployment Architecture

```
Internet
      │
      ▼
Route53 (Future)
      │
      ▼
Elastic IP
      │
      ▼
Windows EC2
      │
      ▼
IIS
      │
URL Rewrite + ARR
      │
      ▼
FastAPI
      │
      ▼
PostgreSQL
```

---

# Local Deployment

Run PostgreSQL

↓

Run FastAPI

↓

Run Next.js

↓

Open Browser

```
http://localhost:3000
```

---

# Production Deployment

Step 1

Launch Windows Server EC2

---

Step 2

Install

- IIS
- URL Rewrite
- ARR
- Python
- Git
- Node.js

---

Step 3

Clone Repository

```
git clone https://github.com/<organization>/VALP-SYSTEMS.git
```

---

Step 4

Backend Setup

```
python -m venv .venv

pip install -r requirements.txt
```

---

Step 5

Frontend Setup

```
npm install

npm run build
```

---

Step 6

Configure Environment Variables

Backend

```
DATABASE_URL

SECRET_KEY

ENVIRONMENT
```

Frontend

```
NEXT_PUBLIC_API_URL
```

---

Step 7

Run Database Migrations

```
alembic upgrade head
```

---

Step 8

Start FastAPI

```
uvicorn app.main:app
```

---

Step 9

Configure IIS

- Create Website
- Configure Reverse Proxy
- Enable HTTPS
- Configure Security Headers

---

Step 10

Verify

- Website
- APIs
- Database
- Contact Form

---

# IIS Configuration

Install

- URL Rewrite

- Application Request Routing

Reverse Proxy

```
IIS

↓

localhost:8000
```

---

# Environment Variables

Backend

```
DATABASE_URL

SECRET_KEY

ENVIRONMENT
```

Frontend

```
NEXT_PUBLIC_API_URL
```

---

# HTTPS

Current

Self-signed certificate

Production

Trusted SSL Certificate

Future

AWS Certificate Manager

---

# Database Deployment

Current

Local PostgreSQL

Future

Amazon RDS PostgreSQL

---

# Logging

Current

Application Logs

Future

CloudWatch

Loki

---

# Monitoring

Current

Health API

Future

CloudWatch

Prometheus

Grafana

---

# Backup Strategy

Development

Manual

Production

Daily Backup

Future

Automated Snapshots

Point-in-Time Recovery

---

# Rollback Strategy

If deployment fails

↓

Restore previous application version

↓

Restore database backup if required

↓

Validate services

↓

Resume traffic

---

# CI/CD (Future)

Developer

↓

GitHub

↓

GitHub Actions

↓

Build

↓

Test

↓

Deploy

↓

Production

---

# Security Checklist

- HTTPS Enabled
- Environment Variables Configured
- Secrets Not Stored in Git
- Database Credentials Secured
- Security Groups Restricted
- Firewall Configured
- Latest Windows Updates Installed

---

# Deployment Validation Checklist

Frontend

- Home Page
- About Page
- Services
- Contact Form

Backend

- Health Endpoint
- APIs
- Swagger

Database

- Connectivity
- Migrations
- Tables

Infrastructure

- IIS
- Firewall
- SSL
- Logs

---

# Future Deployment Strategy

Version 1

Windows EC2

↓

Version 2

Docker

↓

Version 3

GitHub Actions

↓

Version 4

Amazon ECR

↓

Version 5

Amazon ECS

↓

Version 6

Amazon EKS

↓

Version 7

Blue/Green Deployment

↓

Version 8

Multi-Region Deployment

---

# Revision History

| Version | Date | Description |
|----------|------|-------------|
| 1.0 | July 2026 | Initial Deployment Guide |