from pydantic import BaseModel
from enum import Enum

class RoleEnum(str, Enum):
    KMF_ADMIN = "KMF_ADMIN"
    UNION_ADMIN = "UNION_ADMIN"
    WSD_ADMIN = "WSD_ADMIN"
    DEPOT_ADMIN = "DEPOT_ADMIN"
    RETAILER_USER = "RETAILER_USER"
    SALESFORCE_AGENT = "SALESFORCE_AGENT"

class CreateUser(BaseModel):
    username: str
    password: str
    email: str | None = None
    full_name: str | None = None
    roles: RoleEnum = RoleEnum.RETAILER_USER