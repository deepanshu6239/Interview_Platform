# Interview Platform

A Live Technical Interview and Assessment Platform with Isolated Code Execution.

## Overview

Interview Platform is a backend-driven application designed to simplify technical interviews and coding assessments. It allows interviewers to manage interviews, create coding questions, and define test cases for evaluating candidates.

The platform aims to provide a secure and structured environment for conducting technical assessments.

## Tech Stack

### Backend
- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- Pydantic
- JWT Authentication
- Argon2 Password Hashing

### Planned Technologies
- React
- Vite
- Tailwind CSS
- Monaco Editor
- Docker
- WebSockets

## Implemented Features

- User registration and authentication
- Password hashing using Argon2
- JWT-based authentication
- Role-based user management
- Interview creation and management
- Coding question management
- Test case creation and retrieval
- Protected API endpoints
- PostgreSQL database integration
- Database migrations using Alembic

## Project Structure

```text
Interview-Platform/
└── backend/
    ├── alembic/
    ├── app/
    │   ├── core/
    │   ├── database/
    │   ├── models/
    │   ├── routes/
    │   ├── schemas/
    │   └── services/
    ├── tests/
    ├── alembic.ini
    └── requirements.txt
```

## Current Development Status

Backend foundation and core interview management APIs have been implemented.

Upcoming milestones:
- Isolated code execution using Docker
- Code submission and evaluation system
- React frontend
- Integrated code editor
- Real-time interview collaboration using WebSockets

## Project Goal

Build a secure, scalable and interactive platform for conducting live technical interviews and automated coding assessments.

---

**Status:** In Development