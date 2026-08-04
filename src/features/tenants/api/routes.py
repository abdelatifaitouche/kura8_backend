from fastapi import APIRouter
from src.features.tenants.api.schemas.tenant import CreateTenantRequest

router = APIRouter(prefix="/tenant")


@router.post("/")
async def create_tenant(data: CreateTenantRequest):
    return
