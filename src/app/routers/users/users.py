from fastapi import APIRouter  # , Depends
from src.app.routers.users.user_list import router as list_router
from src.app.routers.users.info.info import users_info_router
from src.app.routers.users.info.count import router as count_router
# from src.app.routers.jwt.last_seen import get_current_user_and_update_last_seen


users_router = APIRouter(prefix="/users", tags=["Users"],
                         # dependencies=[Depends(get_current_user_and_update_last_seen)]
                         # response_model = None
                         )

# Подключаем части
users_router.include_router(list_router)
users_router.include_router(users_info_router)
users_router.include_router(count_router)
