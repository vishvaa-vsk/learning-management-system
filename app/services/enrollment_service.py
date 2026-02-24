from fastapi import HTTPException
from app.models.enrollment_model import Enrollment
from app.repositories.enrollment_repository import EnrollmentRepository
from app.repositories.student_repository import StudentRepository
from app.repositories.course_repository import CourseRepository
from app.schemas.enrollment_schema import EnrollmentCreate, EnrollmentByStudentResponse


class EnrollmentService:

    def __init__(
        self,
        enrollment_repository: EnrollmentRepository,
        student_repository: StudentRepository,
        course_repository: CourseRepository,
    ):
        self.enrollment_repository = enrollment_repository
        self.student_repository = student_repository
        self.course_repository = course_repository

    def enroll_student(self, data: EnrollmentCreate) -> Enrollment:
        student = self.student_repository.get_by_id(data.student_id)
        if not student:
            raise HTTPException(status_code=404, detail="Student not found")

        course = self.course_repository.get_by_id(data.course_id)
        if not course:
            raise HTTPException(status_code=404, detail="Course not found")

        if self.enrollment_repository.exists(data.student_id, data.course_id):
            raise HTTPException(status_code=400, detail="Already enrolled")

        new_id = len(self.enrollment_repository.get_all()) + 1
        enrollment = Enrollment(id=new_id, student_id=data.student_id, course_id=data.course_id)
        return self.enrollment_repository.create(enrollment)

    def get_all_enrollments(self) -> list[Enrollment]:
        return self.enrollment_repository.get_all()

    def get_enrollments_by_student(self, student_id: int) -> list[EnrollmentByStudentResponse]:
        student = self.student_repository.get_by_id(student_id)
        if not student:
            raise HTTPException(status_code=404, detail="Student not found")

        enrollments = self.enrollment_repository.get_by_student(student_id)
        result = []
        for e in enrollments:
            course = self.course_repository.get_by_id(e.course_id)
            result.append(EnrollmentByStudentResponse(course_id=e.course_id, course_title=course.title))
        return result

    def get_enrollments_by_course(self, course_id: int) -> list[Enrollment]:
        course = self.course_repository.get_by_id(course_id)
        if not course:
            raise HTTPException(status_code=404, detail="Course not found")

        return self.enrollment_repository.get_by_course(course_id)
