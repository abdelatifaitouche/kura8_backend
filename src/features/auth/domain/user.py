from dataclasses import dataclass
from uuid import UUID, uuid4


@dataclass
class User:
    id: UUID
    email: str
    hashed_password: str

    @classmethod
    def create(cls, *, email: str, hashed_password: str) -> "User":
        user = cls(
            id=uuid4(),
            email=email,
            hashed_password=hashed_password,
        )
        return user
