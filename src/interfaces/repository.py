from abc import ABC, abstractmethod


class IRepository(ABC):
    @abstractmethod
    async def save(self, *args, **kwargs):
        raise NotImplementedError("Repository save mehtod must be implemented")

    @abstractmethod
    async def get_by_id(self, *args, **kwargs):
        raise NotImplementedError("Repository get by id method must be implemented")

    @abstractmethod
    async def update(self, *args, **kwargs):
        raise NotImplementedError("Repository update method must be implemented")

    @abstractmethod
    async def delete(self, *args, **kwargs):
        raise NotImplementedError("Repository delete method must be implemented")
