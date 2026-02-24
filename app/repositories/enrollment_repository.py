from app.models.enrollment_model import Enrollment
from app.core.db import enrollments_db


class EnrollmentRepository:

    def create(self, enrollment: Enrollment) -> Enrollment:
        enrollments_db.append(enrollment)
        return enrollment

    def get_all(self) -> list[Enrollment]:
        return enrollments_db

    def get_by_student(self, student_id: int) -> list[Enrollment]:
        return [e for e in enrollments_db if e.student_id == student_id]

    def get_by_course(self, course_id: int) -> list[Enrollment]:
        return [e for e in enrollments_db if e.course_id == course_id]

    def exists(self, student_id: int, course_id: int) -> bool:
        for e in enrollments_db:
            if e.student_id == student_id and e.course_id == course_id:
                return True
        return False
