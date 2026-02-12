from fastapi import APIRouter  # , HTTPException
from src.app.routers.users.user_list import (Session,
                                             Depends,
                                             get_db,
                                             models,
                                             logger)
# from src.settings import settings


router = APIRouter()
logger.info('Endpoint starting')


@router.get('/count', response_model=dict[str, int])
def get_count_users(db: Session = Depends(get_db)):

    return {'count_users': len(db.query(models.User).all())}
