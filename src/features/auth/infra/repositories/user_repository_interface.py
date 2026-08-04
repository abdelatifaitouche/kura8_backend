from abc import ABC, abstractmethod


class IUserRepository(ABC):
    @abstractmethod
    async def save(self, *args, **kwargs):
        raise NotImplementedError("")

    @abstractmethod
    async def get_by_email(self, email: str):
        raise NotImplementedError("Get by email must be implemented")
