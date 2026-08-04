from fastapi import APIRouter


router = APIRouter(prefix="/auth")


@router.post("/register/")
async def register_user():
    return


@router.post("/login/")
async def login():
    return


@router.get("/refresh")
async def refresh():
    return
