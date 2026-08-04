from dataclasses import dataclass
from src.features.tenants.domain.tenant_states import PlanTier


@dataclass(frozen=True)
class CreateTenant:
    name: str
    plan_tier: PlanTier
    max_users: int
