# app/routers/users.py
from fastapi import APIRouter, Depends, Header, HTTPException
from sqlalchemy.orm import Session
from server.app.schemas import UserResponse, UserPhoneSchema
from databases import models
from databases.dependencies import get_db
from auth.config import SECRET_KEY_FOR_REGISTRATION
router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/", response_model=list[UserResponse])
def get_users(db: Session = Depends(get_db)):
    return db.query(models.User).all()
@router.get('/indefications', response_model=list[UserPhoneSchema])
def get_indefications(db: Session = Depends(get_db),
    secret_key: str = Header(None, alias="X-Secret-Key")):
    if SECRET_KEY_FOR_REGISTRATION != secret_key:
        raise HTTPException(status_code=403, detail='Forbideden')
    return db.query(models.User.phone_number).all()
