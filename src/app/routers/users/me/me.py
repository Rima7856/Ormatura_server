from src.app.routers.users.user_list import logger
from src.app.schemas import UserResponse
from src.app.routers.jwt.user import get_current_user
from src.app.databases.dependencies import get_db
from src.app.routers.jwt.last_seen import get_current_user_and_update_last_seen

from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials


logger.info('Endpoint starting')
security = HTTPBearer()
router = APIRouter(dependencies=[Depends(get_current_user_and_update_last_seen)])


@router.get('/me', response_model=UserResponse)
def info_me(credentials: HTTPAuthorizationCredentials = Depends(security),
            db: Session = Depends(get_db)):
    user = get_current_user(credentials, db)

    if not user:
        raise HTTPException(status_code=401, detail="Invalid token")

    return user
