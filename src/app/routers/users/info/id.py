from fastapi import APIRouter, HTTPException
from src.app.routers.users.templates.schemas import UserInfoResponse
from src.app.routers.users.user_list import (Session,
                                             Depends,
                                             get_db,
                                             models,
                                             logger)
# from src.settings import settings


router = APIRouter()
logger.info('Endpoint starting')


@router.get('/id', response_model=UserInfoResponse)
def get_user_by_id(user_id: str, db: Session = Depends(get_db)):
    user = db.get(models.User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return {"user": user}
