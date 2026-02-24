from fastapi import HTTPException
from app.models.student_model import Student
from app.repositories.student_repository import StudentRepository
from app.schemas.student_schema import StudentCreate


class StudentService:

    def __init__(self, repository: StudentRepository):
        self.repository = repository

    def register_student(self, data: StudentCreate) -> Student:
        existing = self.repository.get_by_email(data.email)
        if existing:
            raise HTTPException(status_code=400, detail="Email already registered")

        new_id = len(self.repository.get_all()) + 1
        student = Student(id=new_id, name=data.name, email=data.email)
        return self.repository.create(student)

    def get_student(self, student_id: int) -> Student:
        student = self.repository.get_by_id(student_id)
        if not student:
            raise HTTPException(status_code=404, detail="Student not found")
        return student
