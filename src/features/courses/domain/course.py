from dataclasses import dataclass, field
from uuid import UUID, uuid4
from src.features.courses.domain.course_state import CourseStatus, CourseType, CourseLevel, PaceType, CourseLanguage
from src.features.courses.domain.price import Price
from src.features.courses.domain.course_code import CourseCode

@dataclass
class Course:
    id: UUID
    # category_id: UUID | None = None
    course_title: str
    description: str
    status: CourseStatus
    price: Price    
    course_code: CourseCode
    duration: int # Hours
    level: CourseLevel
    pace: PaceType
    language: set[CourseLanguage] = field(default_factory=set)
    course_types: set[CourseType] = field(default_factory=set)
    # prerequisites: set[UUID] | None = field(default_factory=set)
    # topics: set[UUID] | None = field(default_factory=set)
    # Add program

    @classmethod
    def create(
        cls,
        *,
        course_title: str,
        description: str,
        course_types: set[CourseType] | list[CourseType],
        course_code: CourseCode,
        duration: int,
        level: CourseLevel,
        pace: PaceType,
        language: set[CourseLanguage] | list[CourseLanguage],
        price: Price
    ) -> "Course":

        types_set = set(course_types) if course_types else set()
        language_set = set(language) if language else set()
        cls._validation(course_title, description, types_set,  duration, level, pace, language_set)
        course = cls(
            id=uuid4(),
            course_title=course_title,
            description=description,
            status=CourseStatus.ACTIVE,
            course_types=types_set,
            course_code=course_code,
            duration=duration,
            level=level,
            pace=pace,
            language=language_set,
            price = price
        )
        return course

    @staticmethod
    def _validation(course_title: str, description: str, course_types: set[CourseType], duration: int, level: CourseLevel, pace: PaceType, language: set[CourseLanguage]):
        if not course_title or course_title.strip() == "":
            raise ValueError(
                "Invalid Course Title",
            )
        if not description or description.strip() == "":
            raise ValueError(
                "Invalid Course Description",
            )
        if not course_types:
            raise ValueError(
                "Invalid Course Types",
            )
        if duration <= 0:
            raise ValueError(
                "Invalid Course Duration. Must be a positive integer.",
            )
        if not isinstance(level, CourseLevel):
            raise ValueError(
                "Invalid Course Level.",
            )
        if not isinstance(pace, PaceType):
            raise ValueError(
                "Invalid Course Pace.",
            )
        if not language:
            raise ValueError(
                "Invalid Course Language.",
            )

    def update(
        self,
        course_title: str | None = None,
        description: str | None = None,
        course_types: set[CourseType] | list[CourseType] | None = None,
        duration: int | None = None,
        level: CourseLevel | None = None,
        pace: PaceType | None = None,
        language: set[CourseLanguage] | list[CourseLanguage] | None = None,
        price: Price | None = None
    ):
        new_title = self.course_title if course_title is None else course_title
        new_desc = self.description if description is None else description
        new_types = self.course_types if course_types is None else set(course_types)
        new_duration = self.duration if duration is None else duration
        new_level = self.level if level is None else level
        new_pace = self.pace if pace is None else pace
        new_language = self.language if language is None else set(language)
        new_price = self.price if price is None else price

        self._validation(new_title, new_desc, new_types, new_duration, new_level, new_pace, new_language)

        self.course_title = new_title.strip()
        self.description = new_desc.strip()
        self.course_types = new_types
        self.duration = new_duration
        self.level = new_level
        self.pace = new_pace
        self.language = new_language
        self.price = new_price

    def deactivate(self):
        if self.status == CourseStatus.IN_ACTIVE:
            raise ValueError("Course Already deactivated")
        self.status = CourseStatus.IN_ACTIVE

    def activate(self):
        if self.status == CourseStatus.ACTIVE:
            raise ValueError("Course Already activated")
        self.status = CourseStatus.ACTIVE
