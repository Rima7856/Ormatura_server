import logging

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.app.routers.users.templates.schemas import UserListResponse
from src.app.databases import models
from src.app.databases.dependencies import get_db


logger = logging.getLogger("ormatura")
logger.info('Router starting')


router = APIRouter()


@router.get("/", response_model=UserListResponse)
def get_users(db: Session = Depends(get_db)):
    return {'data': db.query(models.User).all()}
