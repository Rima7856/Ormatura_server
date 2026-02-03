from fastapi import APIRouter, Depends
from src.app.routers.settings.me.me import users_me_router as me_router
from src.app.routers.jwt.last_seen import get_current_user_and_update_last_seen


settings_router = APIRouter(prefix="/settings", tags=["Settings"],
                            dependencies=[Depends(get_current_user_and_update_last_seen)]
                            # response_model = None
                            )

# Подключаем части

settings_router.include_router(me_router)
