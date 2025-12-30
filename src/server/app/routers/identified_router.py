import logging
from fastapi import APIRouter  # , Depends, HTTPException, Header


logger = logging.getLogger("ormatura")
logger.info('Router starting')
router = APIRouter(prefix="", tags=["Status"])


@router.get("/")
def read_root():
    return {"Status": "Server is running"}


@router.get("/health")
def health_check():
    return {"status": "ok"}
