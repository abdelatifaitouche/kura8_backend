from dataclasses import dataclass
from uuid import UUID, uuid4
from datetime import datetime
from src.features.tenants.domain.tenant_states import TenantStatus, PlanTier


@dataclass
class Tenant:
    id: UUID
    slug: str
    name: str
    max_users: int
    plan_tier: PlanTier
    status: TenantStatus

    created_at: datetime
    updated_at: datetime

    @classmethod
    def create(
        cls,
        *,
        name: str,
        max_users: int,
        plan_tier: PlanTier,
    ) -> "Tenant":

        cls._validate(name, max_users, plan_tier)

        slug = cls._generate_slug(name)

        tenant = cls(
            id=uuid4(),
            slug=slug,
            name=name,
            max_users=max_users,
            plan_tier=plan_tier,
            status=TenantStatus.TRIAL,
            created_at=datetime.now(),
            updated_at=datetime.now(),
        )
        return tenant

    @classmethod
    def _validate(
        cls,
        name: str,
        max_users: int,
        plan_tier: PlanTier,
    ):
        return

    @classmethod
    def _generate_slug(cls, name: str) -> str:
        """NEEDS MORE SEARCH ABOUT THIS AM NOT SURE"""
        return name
