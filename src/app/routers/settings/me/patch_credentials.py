import logging

from fastapi import APIRouter, Depends
from fastapi.security import HTTPBearer

from src.app.routers.jwt.last_seen import get_current_user_and_update_last_seen

security = HTTPBearer()
logger = logging.getLogger("ormatura")
logger.info('Router starting')


router = APIRouter()


@router.patch("/username")
def change_username(user=Depends(get_current_user_and_update_last_seen)
                    ):
    return {'data': 'none'}


@router.patch("/password")
def change_password(user=Depends(get_current_user_and_update_last_seen)
                    ):
    return {'data': 'none'}
