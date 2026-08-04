from enum import StrEnum


class TenantType(StrEnum):
    CLIENT = "CLIENT"
    SYSTEM = "SYSTEM"


class TenantStatus(StrEnum):
    TRIAL = "TRIAL"
    ACTIVE = "ACTIVE"
    PAST_DUE = "PAST_DUE"
    SUSPENDED = "SUSPENDED"
    DEACTIVATED = "DEACTIVATED"


class PlanTier(StrEnum):
    FREE = "FREE"
    STARTER = "STARTER"
    PREMIUM = "PREMIUM"
    ENTREPRISE = "ENTREPRISE"
