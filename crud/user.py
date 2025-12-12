from backend.models.models import User
from sqlmodel import Session,select
from db import get_session
from fastapi import Depends
from typing import Annotated

db_dependency = Annotated[Session,Depends(get_session)]
def get_user(db:db_dependency, username: str):
    user = db.get(User,username)
    
    # user = db.exec(select(User).where(User.username == username)).first()
    return user