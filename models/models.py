from sqlmodel import SQLModel, Field, Relationship
from uuid import UUID, uuid4
from typing import Optional, List
from datetime import datetime, date
from enum import Enum
from decimal import Decimal


# -------------------------
# ENUMS
# -------------------------
class RoleEnum(str, Enum):
    KMF_ADMIN = "KMF_ADMIN"
    UNION_ADMIN = "UNION_ADMIN"
    WSD_ADMIN = "WSD_ADMIN"
    DEPOT_ADMIN = "DEPOT_ADMIN"
    RETAILER_USER = "RETAILER_USER"
    SALESFORCE_AGENT = "SALESFORCE_AGENT"


class OrgTypeEnum(str, Enum):
    KMF = "KMF"
    UNION = "UNION"
    WSD = "WSD"
    DEPOT = "DEPOT"
    RETAILER = "RETAILER"


class IndentSourceEnum(str, Enum):
    RETAILER_PANEL = "RETAILER_PANEL"
    SALES_AGENT = "SALES_AGENT"
    SYSTEM = "SYSTEM"


class IndentStatusEnum(str, Enum):
    DRAFT = "DRAFT"
    RAISED = "RAISED"
    APPROVED = "APPROVED"
    PARTIAL = "PARTIAL"
    FULFILLED = "FULFILLED"
    CANCELLED = "CANCELLED"


class PaymentMethodEnum(str, Enum):
    CASH = "CASH"
    CARD = "CARD"
    UPI = "UPI"
    CREDIT = "CREDIT"


# -------------------------
# LINK TABLES
# -------------------------
# class RouteAgentLink(SQLModel, table=True):
#     route_id: UUID = Field(foreign_key="salesforceroute.id", primary_key=True)
#     agent_id: UUID = Field(foreign_key="salesforceagent.id", primary_key=True)


# class OrgUserLink(SQLModel, table=True):
#     org_id: UUID = Field(foreign_key="organization.id", primary_key=True)
#     user_id: UUID = Field(foreign_key="user.id", primary_key=True)


# -------------------------
# USER MODEL
# -------------------------
class User(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    username: str
    email: Optional[str] = None
    full_name: Optional[str] = None
    is_active: bool = True
    password: str
    role: RoleEnum = Field(default=RoleEnum.RETAILER_USER)

    # organizations: List["Organization"] = Relationship(
    #     back_populates="users", link_model=OrgUserLink
    # )


# -------------------------
# ORGANIZATION
# -------------------------
# class Organization(SQLModel, table=True):
#     id: UUID = Field(default_factory=uuid4, primary_key=True)
#     name: str
#     org_type: OrgTypeEnum
#     code: Optional[str] = None
#     address: Optional[str] = None
#     phone_number: Optional[str] = None
#     email: Optional[str] = None
#     parent_org_id: Optional[UUID] = Field(default=None, foreign_key="organization.id")

#     parent_org: Optional["Organization"] = Relationship(back_populates="child_orgs", sa_relationship_kwargs={"remote_side": "Organization.id"})
#     child_orgs: List["Organization"] = Relationship(back_populates="parent_org")

#     users: List[User] = Relationship(back_populates="organizations", link_model=OrgUserLink)
#     routes: List["SalesforceRoute"] = Relationship(back_populates="organization")


# -------------------------
# SALESFORCE ROUTE
# -------------------------
# class SalesforceRoute(SQLModel, table=True):
#     id: UUID = Field(default_factory=uuid4, primary_key=True)
#     route_name: str
#     code: Optional[str] = None
#     organization_id: Optional[UUID] = Field(default=None, foreign_key="organization.id")

#     organization: Optional[Organization] = Relationship(back_populates="routes")
#     agents: List["SalesforceAgent"] = Relationship(back_populates="routes", link_model=RouteAgentLink)


# -------------------------
# SALESFORCE AGENT
# -------------------------
# class SalesforceAgent(SQLModel, table=True):
#     id: UUID = Field(default_factory=uuid4, primary_key=True)
#     name: str
#     phone_number: Optional[str] = None
#     email: Optional[str] = None
#     employee_code: Optional[str] = None
#     organization_id: Optional[UUID] = Field(default=None, foreign_key="organization.id")

#     organization: Optional[Organization] = Relationship()
#     routes: List[SalesforceRoute] = Relationship(back_populates="agents", link_model=RouteAgentLink)


# -------------------------
# PRODUCT
# -------------------------
class Product(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    name: str
    code: Optional[str] = None
    description: Optional[str] = None
    price: Decimal = Field(default=0)

#     organization_id: Optional[UUID] = Field(default=None, foreign_key="organization.id")
#     organization: Optional[Organization] = Relationship(back_populates="products")


# Organization.products = Relationship(back_populates="organization", sa_relationship_kwargs={"cascade": "all, delete"})


# -------------------------
# INVENTORY
# -------------------------
# class Inventory(SQLModel, table=True):
#     id: UUID = Field(default_factory=uuid4, primary_key=True)
#     product_id: UUID = Field(foreign_key="product.id")
#     organization_id: UUID = Field(foreign_key="organization.id")
#     quantity: int = 0
#     last_updated: datetime = Field(default_factory=datetime.utcnow)

#     product: Optional[Product] = Relationship()
#     organization: Optional[Organization] = Relationship()


# -------------------------
# INDENT
# -------------------------
# class Indent(SQLModel, table=True):
#     id: UUID = Field(default_factory=uuid4, primary_key=True)
#     indent_number: str
#     created_at: datetime = Field(default_factory=datetime.now())
#     status: IndentStatusEnum = Field(default=IndentStatusEnum.DRAFT)
#     source: IndentSourceEnum = Field(default=IndentSourceEnum.RETAILER_PANEL)
#     created_by_user_id: Optional[UUID] = Field(default=None, foreign_key="user.id")
#     retailer_id: Optional[UUID] = Field(default=None, foreign_key="organization.id")

#     created_by_user: Optional[User] = Relationship()
#     retailer: Optional[Organization] = Relationship()


# -------------------------
# ORDER
# -------------------------
# class Order(SQLModel, table=True):
#     id: UUID = Field(default_factory=uuid4, primary_key=True)
#     order_number: str
#     indent_id: Optional[UUID] = Field(default=None, foreign_key="indent.id")
#     created_at: datetime = Field(default_factory=datetime.utcnow)
#     total_amount: Decimal = Field(default=0)
#     payment_method: PaymentMethodEnum = Field(default=PaymentMethodEnum.CASH)

#     indent: Optional[Indent] = Relationship(back_populates="orders")


# Indent.orders = Relationship(back_populates="indent", sa_relationship_kwargs={"cascade": "all, delete"})


# -------------------------
# INVOICE
# -------------------------
# class Invoice(SQLModel, table=True):
#     id: UUID = Field(default_factory=uuid4, primary_key=True)
#     invoice_number: str
#     order_id: UUID = Field(foreign_key="order.id")
#     created_at: date = Field(default_factory=date.today)
#     total: Decimal = Field(default=0)

#     order: Optional[Order] = Relationship()


# -------------------------
# RETAIL SALE
# -------------------------
# class RetailSale(SQLModel, table=True):
#     id: UUID = Field(default_factory=uuid4, primary_key=True)
#     retailer_id: UUID = Field(foreign_key="organization.id")
#     product_id: UUID = Field(foreign_key="product.id")
#     quantity_sold: int
#     sale_date: date = Field(default_factory=date.today)

#     retailer: Optional[Organization] = Relationship()
#     product: Optional[Product] = Relationship()
