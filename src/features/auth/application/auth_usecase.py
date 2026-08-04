from src.features.auth.application.commands import CreateUser
from src.features.auth.domain.user import User
from src.features.auth.services.password_services import hash_password, verify_password
from src.features.auth.infra.repositories.user_repository_interface import (
    IUserRepository,
)


class AuthUC:
    def __init__(self, repo: IUserRepository):
        self.repo: IUserRepository = repo

    async def register_user(self, data: CreateUser) -> User:

        if await self.repo.get_by_email(data.email):
            raise Exception("Auth Error ")  # dont forget the App Exceptions

        hashed_password: str = hash_password(data.password)

        user: User = User.create(
            email=data.email,
            hashed_password=hashed_password,
        )

        return await self.repo.save(user)
