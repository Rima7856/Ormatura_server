# app/routers/users.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from server.app.schemas import UserResponse
from general import models
from general.dependencies import get_db
from general.database import SessionLocal
router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/", response_model=list[UserResponse])
def get_users(db: Session = Depends(get_db)):
    return db.query(models.User).all()
