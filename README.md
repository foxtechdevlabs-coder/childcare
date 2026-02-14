# Little Spark API

A comprehensive childcare management system built with FastAPI, designed to streamline operations for childcare centers, parents, and administrators.

## Overview

Little Spark API is a robust backend system that facilitates the management of childcare centers, student enrollment, attendance tracking, parent communication, and administrative tasks. The system supports multiple user roles including Super Admins, Managers, Center Heads, Clients, and Parents.

## Features

### User Management
- **Multi-role authentication system** (Super Admin, Manager, Center Head, Client, Parent)
- **JWT-based authentication** with access and refresh tokens
- **OTP verification** for secure password reset
- **User profile management** with role-based access control

### Center Management
- **Center registration and management**
- **Center head assignment and administration**
- **Slot management** with availability tracking
- **Center-specific activity tracking**

### Student Management
- **Student enrollment and profile management**
- **Parent-student relationship tracking**
- **Student milestone tracking**
- **Document management** (birth certificates, vaccine records)

### Attendance & Scheduling
- **Real-time attendance tracking** for students and center heads
- **Check-in/check-out functionality**
- **Monthly attendance reports**
- **Downloadable attendance records**

### Communication & Engagement
- **Feed system** with image sharing capabilities
- **Announcement management**
- **Chat functionality**
- **Notification system**
- **Parenting facts and tips**

### Activities & Events
- **Activity creation and management**
- **Event scheduling and calendar integration**
- **Dhinasari activity tracking**
- **Student activity monitoring**

### Leave Management
- **Leave application system**
- **Leave approval workflow**
- **Leave balance tracking**
- **Document attachment support**

### Dashboard & Analytics
- **Role-specific dashboards**
- **Real-time statistics**
- **Calendar event integration**
- **Feedback management system**

### Payment Integration
- **Razorpay payment gateway integration**
- **Slot booking with payment verification**
- **Payment session management**

## Technology Stack

- **Framework**: FastAPI
- **Database**: PostgreSQL with SQLAlchemy ORM
- **Authentication**: JWT (JSON Web Tokens)
- **Payment**: Razorpay
- **Email**: SMTP integration
- **Migration**: Alembic
- **Deployment**: Azure Web Apps with GitHub Actions

## Prerequisites

- Python 3.12+
- PostgreSQL database
- SMTP server for email functionality
- Razorpay account for payment processing

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd childcare-api
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Configuration**
   
   Create `.env.dev` for development:
   ```env
   DATABASE_URL=postgresql://username:password@host:port/database
   SECRET_KEY=your-secret-key
   REFRESH_SECRET_KEY=your-refresh-secret-key
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=300
   REFRESH_TOKEN_EXPIRE_MINUTES=10080
   SMTP_HOST=smtp.gmail.com
   SMTP_PORT=587
   FROM_EMAIL=your-email@gmail.com
   PASSWORD=your-app-password
   ```

5. **Database Migration**
   ```bash
   alembic upgrade head
   ```

6. **Run the application**
   
   Using Uvicorn:
   ```bash
   uvicorn app.main:app --host localhost --port 8000 --reload
   ```
   
   Using Hypercorn:
   ```bash
   hypercorn app.main:app --bind localhost:8000 --reload
   ```

## API Documentation

Once the server is running, access the interactive API documentation:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`
- **OpenAPI JSON**: `http://localhost:8000/openapi.json`


## Project Structure

```
childcare-api/
├── app/
│   ├── api/v1/
│   │   ├── endpoints/          # API route handlers
│   │   └── api_v1.py          # API router configuration
│   ├── core/
│   │   ├── config.py          # Application configuration
│   │   └── db.py              # Database connection
│   ├── crud/                  # Database operations
│   ├── models/                # SQLAlchemy models
│   ├── schemas/               # Pydantic schemas
│   ├── services/              # Business logic
│   ├── utils/                 # Utility functions
│   └── main.py               # FastAPI application
├── migrations/                # Alembic migrations
├── keys/                     # JWT keys
├── logo/                     # Application assets
├── .github/workflows/        # CI/CD configuration
├── requirements.txt          # Python dependencies
└── server.py                # Server entry point
```

## Security Features

- **JWT Authentication** with access and refresh tokens
- **Password hashing** using bcrypt
- **OTP verification** for password reset
- **Role-based access control** (RBAC)
- **CORS middleware** configuration
- **Environment-based configuration** for sensitive data

## Deployment

The application is configured for deployment on Azure Web Apps with automated CI/CD using GitHub Actions.

### Environment Detection
The application automatically detects the environment based on the hostname and loads the appropriate configuration:
- **Development**: `.env.dev`
- **Production**: `.env.live`

### GitHub Actions Workflow
- Automated testing and deployment on push to `dev` branch
- Python 3.12 environment setup
- Dependency installation and artifact creation
- Azure Web App deployment

## User Roles

1. **Super Admin** - Full system access and management
2. **Super Manager** - Administrative oversight and management
3. **Center Head** - Center-specific management and operations
4. **Client** - Organization-level management
5. **Parent** - Student and family-specific access

## License

This project is proprietary software. All rights reserved.


**Built for better childcare management**
