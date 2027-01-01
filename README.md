# Interview Platform

**A Live Technical Interview and Assessment Platform with Isolated Code Execution.**

## Overview

Interview Platform is a backend-driven application designed to simplify technical interviews and coding assessments.

It enables interviewers to manage interviews, create coding questions, define test cases, and evaluate candidate submissions through automated code execution.

The platform uses Docker-based isolated execution to run submitted Python code with resource restrictions.

## Features

### Authentication and User Management
- User registration and login
- Secure password hashing using Argon2
- JWT-based authentication
- Role-based user management
- Protected API endpoints

### Interview Management
- Interview creation and management
- Interview-related API endpoints
- Database-backed interview records

### Coding Questions and Test Cases
- Coding question management
- Test case creation and retrieval
- Support for public and hidden test cases
- Database-backed test case management

### Code Execution and Evaluation
- Docker-based isolated Python execution
- Automated evaluation against multiple test cases
- Hidden test case evaluation
- Submission status tracking:
  - Accepted
  - Wrong Answer
  - Runtime Error
  - Time Limit Exceeded
- CPU, memory and process restrictions
- Network access disabled inside execution containers
- Read-only container filesystem
- Output size limit implementation

**Note:** The execution environment is an MVP-level sandbox and requires further security hardening before production deployment.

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

### Code Execution
- Docker
- Python 3.12
- Isolated execution containers

### Planned Frontend
- React
- Vite
- Tailwind CSS
- Monaco Editor
- WebSockets

## Project Structure

```text
Interview-Platform/
│
├── backend/
│   ├── alembic/
│   ├── app/
│   │   ├── core/
│   │   ├── database/
│   │   ├── models/
│   │   ├── routes/
│   │   ├── schemas/
│   │   └── services/
│   │
│   ├── tests/
│   ├── alembic.ini
│   └── requirements.txt
│
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.12 or compatible version
- PostgreSQL
- Docker Desktop or Docker Engine
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/deepanshu6239/Interview_Platform.git
cd Interview_Platform
```

### 2. Navigate to Backend

```bash
cd backend
```

### 3. Create Virtual Environment

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment

Create a `.env` file in the backend directory and configure the PostgreSQL connection and JWT secret according to the application settings.

Do not commit environment secrets to GitHub.

### 6. Run Database Migrations

```bash
alembic upgrade head
```

### 7. Start the Backend Server

```bash
python -m uvicorn app.main:app --reload
```

### 8. Open API Documentation

Visit:

```text
http://127.0.0.1:8000/docs
```

## API Documentation

Interactive API documentation is available through FastAPI Swagger UI.

Implemented API areas include:

- Authentication
- User management
- Interviews
- Coding questions
- Test cases
- Code submissions

## Current Development Status

The backend MVP foundation and core functionality have been implemented.

Completed backend milestones:
- Database integration and migrations
- Authentication and user management
- Interview and question management
- Test case management
- Docker-based Python execution
- Automated submission evaluation

## Future Improvements

- React frontend and user dashboards
- Integrated Monaco code editor
- Real-time collaboration using WebSockets
- Live interviewer-candidate sessions
- Additional programming language support
- Further execution sandbox hardening
- Production deployment and monitoring

## Project Goal

Build a secure, scalable and interactive platform for conducting live technical interviews and automated coding assessments.

---

**Current Status:** Backend MVP v1 implemented. Full platform development is ongoing.