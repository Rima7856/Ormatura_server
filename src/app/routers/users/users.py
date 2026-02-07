from fastapi import APIRouter  # , Depends
from src.app.routers.users.user_list import router as list_router
from src.app.routers.users.user_in_db import router as check_router
from src.app.routers.users.user_info import router as user_info_router
# from src.app.routers.jwt.last_seen import get_current_user_and_update_last_seen


users_router = APIRouter(prefix="/users", tags=["Users"],
                         # dependencies=[Depends(get_current_user_and_update_last_seen)]
                         # response_model = None
                         )

# Подключаем части
users_router.include_router(list_router)
users_router.include_router(check_router)
users_router.include_router(user_info_router)
