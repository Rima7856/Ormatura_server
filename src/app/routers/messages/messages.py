from fastapi import APIRouter, Depends

from src.app.routers.messages.conversation import router as conversation_router
from src.app.routers.messages.message_send import router as list_router
from src.app.routers.messages.my import router as my_router
from src.app.routers.messages.delete import router as delete_router
from src.app.routers.jwt.last_seen import get_current_user_and_update_last_seen


messages_router = APIRouter(prefix="/messages", tags=["Messages"],
                            dependencies=[Depends(get_current_user_and_update_last_seen)]
                            # response_model = None
                            )


# Подключаем части
messages_router.include_router(conversation_router)
messages_router.include_router(list_router)
messages_router.include_router(my_router)
messages_router.include_router(delete_router)
