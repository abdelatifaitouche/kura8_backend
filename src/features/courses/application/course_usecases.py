from src.features.courses.domain.course import Course


class CourseUC:
    def __init__(self):
        pass

    async def create_course(
        self,
    ):

        course = Course.create()

        return
