from fastapi import APIRouter, HTTPException
from src.app.routers.users.templates.schemas import UserInfoResponse
from src.app.routers.users.user_list import (Session,
                                             Depends,
                                             get_db,
                                             models,
                                             logger)


router = APIRouter()
logger.info('Endpoint starting')


@router.get('/username', response_model=UserInfoResponse)
def get_user_by_username(username: str, db: Session = Depends(get_db)):
    username = username.strip()
    if not username:
        raise HTTPException(status_code=400, detail="Username cannot be empty")

    user = db.query(models.User).filter(models.User.username == username).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return {"user": user}
