from fastapi import FastAPI, Depends
from sqlmodel import Session, select
from backend.models.models import *
from auth import router
from fastapi.middleware.cors import CORSMiddleware
from db import get_session
from typing import Annotated
from pydantic import BaseModel

app = FastAPI()
app.include_router(router,prefix='/v1/auth',tags=['auth'])

# Allow frontend origin(s)
origins = [
    "http://localhost:5173",  # React dev server
    "http://127.0.0.1:5173",
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
class CreateProduct(BaseModel):
    name: str
    code: str
    description:str
    price:int

db_dependency = Annotated[Session, Depends(get_session)]

@app.get("/")
async def read_root():
    return {"Hello": "World"}

@app.post('/createProduct')
async def create_product(product: CreateProduct,db:db_dependency):
    prod = Product(
        name=product.name,
        code = product.code,
        description=product.description,
        price = product.price
    )
    db.add(prod)
    db.commit()
    db.refresh(prod)
    return prod
# @app.get('/createOrganizaation')
# async def create_organization(org: models.Organization = None):
#     org = models.Organization(name=org.name, 
#                               org_type=models.OrgTypeEnum.CORPORATE,

#                               )
#     return org