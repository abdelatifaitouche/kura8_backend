from src.features.tenants.application.commands import CreateTenant
from src.features.tenants.domain.tenant import Tenant
from src.interfaces.repository import IRepository


class TenantUC:
    def __init__(self, repo: IRepository):
        self.repo: IRepository = repo

    async def create_tenant(self, data: CreateTenant) -> Tenant:

        tenant: Tenant = Tenant.create(
            name=data.name,
            max_users=data.max_users,
            plan_tier=data.plan_tier,
        )

        return await self.repo.save(tenant)
