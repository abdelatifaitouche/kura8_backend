from dataclasses import dataclass
from uuid import UUID, uuid4
from src.features.courses.domain.course_state import CourseStatus


@dataclass
class Course:
    id: UUID
    course_title: str
    description: str
    status: CourseStatus

    @classmethod
    def create(
        cls,
        *,
        course_title: str,
        description: str,
    ) -> "Course":

        cls._validation(course_title, description)
        course = cls(
            id=uuid4(),
            course_title=course_title,
            description=description,
            status=CourseStatus.ACTIVE,
        )
        return course

    @staticmethod
    def _validation(course_title: str, description: str):
        if not course_title or course_title.strip() == "":
            raise ValueError(
                "Invalid Course Title",
            )
        if not description or description.strip() == "":
            raise ValueError(
                "Invalid Course Title",
            )

    def update(
        self,
        course_title: str,
        description: str,
    ):
        return

    def deactivate(self):
        if self.status == CourseStatus.IN_ACTIVE:
            raise ValueError("Course Already deactivated")
        self.status = CourseStatus.IN_ACTIVE

    def activate(self):
        if self.status == CourseStatus.ACTIVE:
            raise ValueError("Course Already activated")
        self.status = CourseStatus.ACTIVE
