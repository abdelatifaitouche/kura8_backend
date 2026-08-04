from enum import StrEnum
import re

COURSE_CODE_REGEX = re.compile(r"^[A-Z0-9\-]{3,12}$")

class CourseStatus(StrEnum):
    ACTIVE = "ACTIVE"
    IN_ACTIVE = "IN_ACTIVE"

class CourseType(StrEnum):
    ONLINE = "ONLINE"
    ON_SITE = "ON_SITE"

class CourseLevel(StrEnum):
    BEGINNER = "BEGINNER"
    INTERMEDIATE = "INTERMEDIATE"
    ADVANCED = "ADVANCED"

class PaceType(StrEnum):
    SELF_PACED = "SELF_PACED"
    INSTRUCTOR_LED = "INSTRUCTOR_LED"

class CourseLanguage(StrEnum):
    ENGLISH = "ENGLISH"
    FRENCH = "FRENCH"
    ARABIC = "ARABIC"

class Currency(StrEnum):
    DZD = "DZD"
    USD = "USD"
    EUR = "EUR"