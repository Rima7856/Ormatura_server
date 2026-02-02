import logging

from fastapi import APIRouter, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

# from sqlalchemy.orm import Session
#
# from src.app.schemas import UserListResponse
# from src.app.databases import models
# from src.app.databases.dependencies import get_db

security = HTTPBearer()
logger = logging.getLogger("ormatura")
logger.info('Router starting')


router = APIRouter()


@router.patch("/username")
def change_username(credentials: HTTPAuthorizationCredentials = Depends(security)):
    return {'data': 'none'}


@router.patch("/password")
def change_password(credentials: HTTPAuthorizationCredentials = Depends(security)):
    return {'data': 'none'}
