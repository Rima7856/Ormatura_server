import logging

from src.app.routers.users.info.id import router as user_info_router
from src.app.routers.users.info.user_in_db import router as user_in_db_router
from src.app.routers.users.info.username import router as user_username_router
from fastapi import APIRouter  # , Depends, HTTPException
from fastapi.security import HTTPBearer  # , HTTPAuthorizationCredentials


logger = logging.getLogger("ormatura")
logger.info('Endpoint starting')
security = HTTPBearer()
users_info_router = APIRouter(prefix="/info")

users_info_router.include_router(user_info_router)
users_info_router.include_router(user_in_db_router)
users_info_router.include_router(user_username_router)
