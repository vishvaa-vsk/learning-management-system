from fastapi import FastAPI
from app.middleware.cors import add_cors_middleware
from app.controllers import student_controller, course_controller, enrollment_controller

app = FastAPI(title="Learning Management System", version="1.0.0")

add_cors_middleware(app)

app.include_router(student_controller.router)
app.include_router(course_controller.router)
app.include_router(enrollment_controller.router)


@app.get("/")
def root():
    return {"message": "LMS API is running"}
