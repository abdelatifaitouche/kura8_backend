from fastapi import APIRouter


router = APIRouter(prefix="/course")


@router.post("/")
async def create_course():
    return
