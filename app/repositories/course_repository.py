from app.models.course_model import Course
from app.core.db import courses_db


class CourseRepository:

    def create(self, course: Course) -> Course:
        courses_db.append(course)
        return course

    def get_by_id(self, course_id: int) -> Course | None:
        for course in courses_db:
            if course.id == course_id:
                return course
        return None

    def get_all(self) -> list[Course]:
        return courses_db
