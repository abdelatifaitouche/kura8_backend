from pydantic import BaseModel, Field, field_validator
from src.features.tenants.domain.tenant_states import PlanTier


class CreateTenantRequest(BaseModel):
    name: str
    max_users: int
    plan_tier: PlanTier
