from dataclasses import dataclass
from uuid import UUID


@dataclass
class Course:
    id: UUID
    course_title: str

    @classmethod
    def create(
        cls,
        *,
        course_title: str,
    ):
        return
