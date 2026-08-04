from src.features.auth.infra.repositories.user_repository_interface import (
    IUserRepository,
)


class UserRepository(IUserRepository):
    def __init__(self):
        pass

    async def save(self):
        return

    async def get_by_email(self, email: str):
        return
