from app.models.student_model import Student
from app.core.db import students_db


class StudentRepository:

    def create(self, student: Student) -> Student:
        students_db.append(student)
        return student

    def get_by_id(self, student_id: int) -> Student | None:
        for student in students_db:
            if student.id == student_id:
                return student
        return None

    def get_by_email(self, email: str) -> Student | None:
        for student in students_db:
            if student.email == email:
                return student
        return None

    def get_all(self) -> list[Student]:
        return students_db
