# Student Management System - Backend API

A production-quality Flask REST API backend for a comprehensive Student Management System with role-based access control, JWT authentication, and MySQL database integration.

## Technology Stack

- **Framework**: Flask 2.3.3
- **Database**: MySQL with SQLAlchemy ORM
- **Authentication**: JWT (JSON Web Tokens)
- **API Communication**: REST API with JSON
- **Python Version**: 3.8+

## Project Structure

```
backend/
├── app/
│   ├── __init__.py              # Flask app factory and extension initialization
│   ├── config.py                # Configuration settings for different environments
│   ├── models/                  # SQLAlchemy ORM models
│   │   ├── __init__.py
│   │   ├── user.py              # User model (Admin & Student accounts)
│   │   ├── student.py           # Student model (Student profiles)
│   │   ├── department.py        # Department model (Academic departments)
│   │   ├── subject.py           # Subject model (Courses/subjects)
│   │   ├── marks.py             # Marks model (Student grades)
│   │   └── attendance.py        # Attendance model (Attendance records)
│   ├── routes/                  # API route blueprints
│   │   ├── __init__.py          # Blueprint registration
│   │   ├── auth.py              # Authentication endpoints (login, register, logout)
│   │   ├── admin.py             # Admin endpoints (CRUD operations)
│   │   └── student.py           # Student endpoints (View-only operations)
│   ├── services/                # Business logic layer
│   │   ├── __init__.py
│   │   ├── auth_service.py      # Authentication logic (JWT, password hashing)
│   │   ├── admin_service.py     # Admin operations logic
│   │   └── student_service.py   # Student operations logic
│   ├── utils/                   # Utility functions and helpers
│   │   ├── __init__.py
│   │   ├── validators.py        # Input validation functions
│   │   └── decorators.py        # Custom decorators (@token_required, @admin_required)
│   └── migrations/              # Database migration files (Flask-Migrate)
├── run.py                       # Application entry point
├── requirements.txt             # Python dependencies
├── .env.example                 # Environment variables template
└── README.md                    # This file
```

## File Responsibilities

### Core Files

#### `app/__init__.py`
- Creates Flask application instance using factory pattern
- Initializes database (SQLAlchemy), migrations (Flask-Migrate), and CORS
- Registers all API blueprints (routes)
- Automatically creates database tables on startup

#### `app/config.py`
- Defines configuration classes for different environments (development, testing, production)
- Manages database URLs, JWT settings, and debug mode
- Uses environment variables for sensitive configuration

#### `run.py`
- Entry point for the application
- Loads environment variables from `.env` file
- Starts the Flask development server with configurable host and port

### Models (Database Layer)

#### `app/models/user.py`
- **Responsibility**: Stores user account information
- **Fields**: id, email (unique), password (hashed), role (admin/student), is_active, timestamps
- **Relationships**: One-to-One with Student model

#### `app/models/student.py`
- **Responsibility**: Stores student profile information linked to user accounts
- **Fields**: id, user_id (FK), roll_number (unique), name, contact, address, department_id, timestamps
- **Relationships**: One-to-One with User, Many-to-One with Department, One-to-Many with Marks and Attendance

#### `app/models/department.py`
- **Responsibility**: Stores academic department information
- **Fields**: id, name (unique), code (unique), description, head_name, is_active
- **Relationships**: One-to-Many with Students and Subjects

#### `app/models/subject.py`
- **Responsibility**: Stores subject/course information
- **Fields**: id, name, code (unique), credits, department_id (FK), description, is_active
- **Relationships**: Many-to-One with Department, One-to-Many with Marks and Attendance

#### `app/models/marks.py`
- **Responsibility**: Stores student grades and marks
- **Fields**: id, student_id (FK), subject_id (FK), semester, marks_obtained, total_marks, grade, is_passed
- **Relationships**: Many-to-One with Student and Subject

#### `app/models/attendance.py`
- **Responsibility**: Stores student attendance records
- **Fields**: id, student_id (FK), subject_id (FK), attendance_date, is_present, remarks
- **Relationships**: Many-to-One with Student and Subject

### Routes (API Endpoints)

#### `app/routes/auth.py`
- **POST /api/auth/login**: User login (returns JWT token)
- **POST /api/auth/register**: User registration (create new account)
- **POST /api/auth/logout**: User logout (requires JWT token)
- **GET /api/auth/me**: Get current user details (requires JWT token)

#### `app/routes/admin.py`
- **Student Management**:
  - GET/POST /api/admin/students - List or create students
  - GET/PUT/DELETE /api/admin/students/<id> - View, update, delete specific student

- **Department Management**:
  - GET/POST /api/admin/departments - List or create departments
  - GET/PUT/DELETE /api/admin/departments/<id> - View, update, delete specific department

- **Subject Management**:
  - GET/POST /api/admin/subjects - List or create subjects
  - GET/PUT/DELETE /api/admin/subjects/<id> - View, update, delete specific subject

- **Marks Management**:
  - GET/POST /api/admin/marks - List or create marks records
  - GET/PUT/DELETE /api/admin/marks/<id> - View, update, delete specific mark

- **Attendance Management**:
  - GET/POST /api/admin/attendance - List or create attendance
  - GET/PUT/DELETE /api/admin/attendance/<id> - View, update, delete attendance record

- **Dashboard**:
  - GET /api/admin/dashboard/stats - Get dashboard statistics

#### `app/routes/student.py`
- **Profile**:
  - GET /api/student/profile - View own profile
  - PUT /api/student/profile - Update own profile

- **Marks**:
  - GET /api/student/marks - View all marks
  - GET /api/student/marks/<id> - View specific mark detail
  - GET /api/student/marks-summary - Get marks summary with GPA

- **Attendance**:
  - GET /api/student/attendance - View all attendance
  - GET /api/student/attendance/<id> - View specific attendance detail
  - GET /api/student/attendance-summary - Get attendance summary with percentages

- **Subjects**:
  - GET /api/student/subjects - View enrolled subjects

### Services (Business Logic)

#### `app/services/auth_service.py`
- **register()**: Create new user account with email and password
- **login()**: Authenticate user and generate JWT token
- **generate_token()**: Create JWT token with user information
- **verify_token()**: Validate and decode JWT token
- **change_password()**: Update user password

#### `app/services/admin_service.py`
- Student CRUD operations (Create, Read, Update, Delete)
- Department CRUD operations
- Subject CRUD operations
- Marks CRUD operations (assignment and grading)
- Attendance CRUD operations (tracking)
- Dashboard statistics aggregation

#### `app/services/student_service.py`
- Retrieve own profile information
- Update own profile (limited fields only)
- View assigned marks (with summary calculations)
- View attendance records (with summary statistics)
- View enrolled subjects
- Calculate attendance percentage per subject
- Calculate GPA and marks summary per semester

### Utilities

#### `app/utils/validators.py`
- **validate_email()**: Check email format validity
- **validate_password()**: Ensure password meets minimum requirements
- **validate_date()**: Verify date format
- **validate_roll_number()**: Validate student roll number format
- **validate_phone()**: Verify phone number format
- **validate_positive_number()**: Check for positive numeric values

#### `app/utils/decorators.py`
- **@token_required**: Verify JWT token in Authorization header and pass current_user
- **@admin_required**: Check if user has admin role (must follow @token_required)
- **@student_required**: Check if user has student role (must follow @token_required)

## Setup Instructions

### 1. Prerequisites
- Python 3.8 or higher
- MySQL Server running
- pip (Python package manager)

### 2. Installation

```bash
# Clone the repository
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configuration

```bash
# Copy .env.example to .env
cp .env.example .env

# Edit .env with your configuration
# Update DATABASE_URL with your MySQL credentials
# Change JWT_SECRET_KEY to a strong random key
```

### 4. Database Setup

```bash
# Create database in MySQL
mysql -u root -p
CREATE DATABASE student_management_dev;
EXIT;

# Run migrations (creates tables)
flask db upgrade
```

### 5. Running the Application

```bash
python run.py
```

The API will be available at `http://localhost:5000`

## API Authentication

### JWT Token Authentication

1. **Login** to get a token:
   ```bash
   POST /api/auth/login
   {
     "email": "user@example.com",
     "password": "password123"
   }
   ```

2. **Use token** in subsequent requests:
   ```
   Authorization: Bearer <your_jwt_token>
   ```

### Available Roles

- **admin**: Full access to all endpoints
- **student**: Access to student-specific endpoints only

## Error Handling

All endpoints return proper HTTP status codes:
- **200**: Success
- **201**: Created successfully
- **400**: Bad request (invalid data)
- **401**: Unauthorized (missing/invalid token)
- **403**: Forbidden (insufficient permissions)
- **404**: Not found
- **500**: Server error

## Security Features

- ✅ JWT-based authentication with token expiration
- ✅ Password hashing using Werkzeug security
- ✅ Role-based authorization (Admin/Student)
- ✅ Input validation on all endpoints
- ✅ CORS enabled for frontend communication
- ✅ Environment variables for sensitive configuration
- ✅ Database transactions for data integrity

## Next Steps

After the backend is created, the frontend will include:
- React.js with Vite frontend application
- Integration with these REST APIs using Axios
- Role-based UI components for Admin and Student portals
