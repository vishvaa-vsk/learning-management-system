from fastapi import HTTPException
from app.models.course_model import Course
from app.repositories.course_repository import CourseRepository
from app.schemas.course_schema import CourseCreate


class CourseService:

    def __init__(self, repository: CourseRepository):
        self.repository = repository

    def create_course(self, data: CourseCreate) -> Course:
        new_id = len(self.repository.get_all()) + 1
        course = Course(id=new_id, title=data.title, duration=data.duration)
        return self.repository.create(course)

    def get_course(self, course_id: int) -> Course:
        course = self.repository.get_by_id(course_id)
        if not course:
            raise HTTPException(status_code=404, detail="Course not found")
        return course

    def get_all_courses(self) -> list[Course]:
        return self.repository.get_all()
