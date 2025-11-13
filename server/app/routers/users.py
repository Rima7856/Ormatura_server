# app/routers/users.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from server.app.schemas import UserResponse
from databases import models
from databases.dependencies import get_db
from databases.database import SessionLocal
router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/", response_model=list[UserResponse])
def get_users(db: Session = Depends(get_db)):
    return db.query(models.User).all()
