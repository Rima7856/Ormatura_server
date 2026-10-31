from fastapi import APIRouter  # , Depends
from src.app.routers.auth.login import router as auth_server_router
from src.app.routers.auth.registration.new_registration import router as registration_router
# from src.app.routers.jwt.last_seen import get_current_user_and_update_last_seen


auth_router = APIRouter(prefix="/auth", tags=["Auth"],
                        # dependencies=[Depends(get_current_user_and_update_last_seen)]
                        # response_model = None
                        )

# Подключаем части
auth_router.include_router(registration_router)
auth_router.include_router(auth_server_router)
