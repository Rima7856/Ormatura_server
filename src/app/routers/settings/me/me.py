from src.app.routers.users.user_list import logger
from src.app.schemas import UserResponse
from src.app.routers.jwt.last_seen import get_current_user_and_update_last_seen
from src.app.routers.settings.me.patch.patch_credentials import router as patch_router

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBearer


logger.info('Endpoint starting')
security = HTTPBearer()
settings_me = APIRouter(prefix="/me")


@settings_me.get('/', response_model=UserResponse)
def info_me(user=Depends(get_current_user_and_update_last_seen)
            ):
    if not user:
        raise HTTPException(status_code=401, detail="Invalid token")

    return user


settings_me.include_router(patch_router)
