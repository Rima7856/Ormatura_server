import logging
logger = logging.getLogger("ormatura")

logger.info(f'Router starting')

from fastapi import APIRouter # , Depends, HTTPException, Header

router = APIRouter(prefix="", tags=["Status"])


@router.get("/")
def read_root():
    return {"Status": "Server is running"}

@router.get("/health")
def health_check():
    return {"status": "ok"}