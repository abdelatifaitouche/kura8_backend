from dataclasses import dataclass
from .course_state import COURSE_CODE_REGEX, Currency

@dataclass(frozen=True)
class CourseCode:
    value: str

    def __post_init__(self):
        normalized = self.value.strip().upper()
        if not COURSE_CODE_REGEX.match(normalized):
            raise ValueError(
                "Invalid Course Code. Must be 3-12 alphanumeric characters or hyphens (e.g., 'CS-101')."
            )
        object.__setattr__(self, "value", normalized)

    def __str__(self) -> str:
        return self.value