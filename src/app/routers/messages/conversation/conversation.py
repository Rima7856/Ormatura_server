from fastapi import APIRouter  # , Depends

from src.app.routers.messages.conversation.id import router as id_router
from src.app.routers.messages.conversation.my import router as my_router


conversation_router = APIRouter(prefix="/conversation")


# Подключаем части
conversation_router.include_router(my_router)
conversation_router.include_router(id_router)
