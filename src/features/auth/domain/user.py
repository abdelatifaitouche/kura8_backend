from dataclasses import dataclass
from uuid import UUID, uuid4


@dataclass
class User:
    id: UUID
    email: str

    @classmethod
    def create(cls, *, email: str):
        return
