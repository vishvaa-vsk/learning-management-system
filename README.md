Case Study: Learning Management System
(LMS) – Course Enrollment Platform
Executive Summary
An EdTech startup (similar to Udemy or Coursera) wants to build a backend system that manages:
• Courses
• Students
• Course enrollments
The system must ensure data integrity, enforce business rules, and provide REST APIs for frontend
applications (Web & Mobile).
The backend will be built using FastAPI following Clean Architecture principles.
Business Problem
The organization currently manages enrollments manually through spreadsheets, which leads to:
• Duplicate enrollments
• No centralized student data
• No validation rules
• No scalability
• Poor reporting capability
The goal is to build a scalable, structured, API-driven enrollment system.
Functional Requirements
Course Management
• Admin can create courses
• View course details
• List available courses
Student Management
• Register new students
• View student profile
Enrollment Management
• Student can enroll in a course
• A student cannot enroll in the same course twice
• View all enrollments
• View enrollments by student
• View enrollments by course
Non-Functional Requirements

Complete Folder Structure
lms_app/
│
├── app/
│ ├── main.py
│ │
│ ├── core/ # Application
configuration
│ │ ├── db.py
│ │
│ ├── models/ # Database models (ORM layer)
│ │ ├── student_model.py
│ │ ├── course_model.py
│ │ └── enrollment_model.py
│ │
│ ├── schemas/ # Pydantic models (validation)
│ │ ├── student_schema.py
Requirement Description
Performance API should handle concurrent requests
Scalability Should support thousands of students
Security Input validation and proper error handling
Documentation Swagger (OpenAPI) auto-documentation
Maintainability Clean Architecture implementation
Extensibility Easy to add payments, certificates, progress tracking
│ │ ├── course_schema.py
│ │ └── enrollment_schema.py
│ │
│ ├── repositories/ # Data access layer
│ │ ├── student_repository.py
│ │ ├── course_repository.py
│ │ └── enrollment_repository.py
│ │
│ ├── services/ # Business logic layer
│ │ ├── student_service.py
│ │ ├── course_service.py
│ │ └── enrollment_service.py
│ │
│ ├── controllers/ # API routes (presentation layer)
│ │ ├── student_controller.py
│ │ ├── course_controller.py
│ │ └── enrollment_controller.py
│ │
│ ├── dependencies/ # Dependency Injection providers
│ │ └── dependencies.py
│ │
│ ├── middleware/ # Cross-cutting concerns
│ │ ├── cors.py
│
│
├── requirements.txt
└── README.md

Clean Architecture Layer Responsibilities
1⃣ main.py
• Entry point of FastAPI application
• Registers middleware
• Includes routers
• Initializes configuration
2⃣ core/
Handles global configuration such as:
• Environment variables
• Database settings
• Security settings (JWT if added later)
• Application constants
3⃣ models/
Represents database tables (if using SQLAlchemy or any ORM):
• Student table
• Course table
• Enrollment table
Defines relationships:
• Many-to-many relationship via Enrollment
4⃣ schemas/
Defines request and response validation models.
Examples:
• StudentCreate
• CourseCreate
• EnrollmentCreate
• StudentResponse
• CourseResponse
Used for:
• Input validation
• Automatic Swagger documentation
• Type safety
5⃣ repositories/
Handles database communication only.
No business rules here.
Examples:
• Create student
• Get course by ID
• Check enrollment exists
6⃣ services/
Contains business logic.
Examples:
• Prevent duplicate enrollment
• Validate student exists
• Validate course exists
• Enforce domain rules
This is the heart of the application.
7⃣ controllers/
Defines API endpoints.
Responsibilities:
• Handle HTTP requests
• Call service layer
• Return appropriate status codes
No database access directly.
8⃣ dependencies/
Handles FastAPI Dependency Injection.
Example:
• Inject repository into service
• Inject service into controller
• Replace repository for testing
This ensures loose coupling.
9⃣ middleware/
Handles cross-cutting concerns:
• CORS
API Design Overview
Course APIs
• Create Course
• Get Course by ID
• List Courses
Student APIs
• Register Student
• Get Student by ID
Enrollment APIs
• Enroll Student in Course
• Get All Enrollments
• Get Enrollments by Student
• Get Enrollments by Course
All APIs follow REST principles.
Clean Architecture Design
The project follows a layered architecture to maintain separation of concerns.
Architecture Flow
Client (Web/Mobile)
↓
Controller (API Layer)
↓
Service Layer (Business Logic)
↓
Repository Layer (Data Access)
↓
Database
Layer Responsibilities
Controller Layer
• Handles HTTP requests
• Validates input using schemas
• Returns proper HTTP status codes
• Delegates logic to service layer
Service Layer
• Contains business rules
• Validates duplicate enrollments
• Handles domain logic
• Orchestrates repositories
Repository Layer
• Interacts with database
• Manages CRUD operations
• Abstracts storage implementation
Schema Layer
• Defines request/response models
• Performs input validation
• Generates Swagger documentation
Dependency Injection Strategy
FastAPI’s dependency injection mechanism is used to:
• Inject service objects into controllers
• Inject repositories into services
• Allow loose coupling between layers
• Improve unit testing capability
This enables:
• Easy mocking during testing
• Swapping database implementations
• Scalability improvements
Data Model Overview
Student Entity
• ID
• Name
• Email
Course Entity
• ID
• Title
• Duration
Enrollment Entity
• ID
• Student ID (Foreign Key)
• Course ID (Foreign Key)
Enrollment forms a many-to-many relationship between students and courses.
LMS – API Sample Documentation
Base URL:
http://localhost:8000
Course APIs
Create Course
Endpoint
POST /courses
Request Body
{
 "title": "Python for Beginners",
 "duration": 40
}
Success Response (201 Created)
{
 "id": 1,
 "title": "Python for Beginners",
 "duration": 40
}
Get All Courses
Endpoint
GET /courses
Success Response (200 OK)
[
 {
 "id": 1,
 "title": "Python for Beginners",
 "duration": 40
 },
 {
 "id": 2,
 "title": "Data Science Fundamentals",
 "duration": 60
 }
]
Get Course by ID
Endpoint
GET /courses/{course_id}
Example:
GET /courses/1
Success Response (200 OK)
{
 "id": 1,
 "title": "Python for Beginners",
 "duration": 40
}
Error Response (404 Not Found)
{
 "detail": "Course not found"
}
Student APIs
Register Student
Endpoint
POST /students
Request Body
{
 "name": "Anita Sharma",
 "email": "anita@gmail.com"
}
Success Response (201 Created)
{
 "id": 1,
 "name": "Anita Sharma",
 "email": "anita@gmail.com"
}
Get Student by ID
Endpoint
GET /students/{student_id}
Example:
GET /students/1
Success Response (200 OK)
{
 "id": 1,
 "name": "Anita Sharma",
 "email": "anita@gmail.com"
}
Error Response (404 Not Found)
{
 "detail": "Student not found"
}
Enrollment APIs
Enroll Student in Course
Endpoint
POST /enrollments
Request Body
{
 "student_id": 1,
 "course_id": 1
}
Success Response (201 Created)
{
 "id": 1,
 "student_id": 1,
 "course_id": 1
}
Duplicate Enrollment (Business Rule Validation)
Error Response (400 Bad Request)
{
 "detail": "Already enrolled"
}
Student Not Found
{
 "detail": "Student not found"
}
Status Code: 404
Course Not Found
{
 "detail": "Course not found"
}
Status Code: 404
Get All Enrollments
Endpoint
GET /enrollments
Success Response (200 OK)
[
 {
 "id": 1,
 "student_id": 1,
 "course_id": 1
 },
 {
 "id": 2,
 "student_id": 2,
 "course_id": 1
 }
]
Get Enrollments by Student
GET /students/{student_id}/enrollments
Example:
GET /students/1/enrollments
Response
[
 {
 "course_id": 1,
 "course_title": "Python for Beginners"
 }
]
HTTP Status Code Summary
Swagger Access
After running FastAPI:
http://localhost:8000/docs