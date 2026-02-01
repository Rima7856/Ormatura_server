from fastapi import APIRouter, Depends
from src.app.routers.chats.chats_list import router as list_router
from src.app.routers.jwt.last_seen import get_current_user_and_update_last_seen


chats_router = APIRouter(prefix="/chats", tags=["Chats"],
                         dependencies=[Depends(get_current_user_and_update_last_seen)]
                         # response_model = None
                         )

# Подключаем части
chats_router.include_router(list_router)
