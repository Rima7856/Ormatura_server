import logging
from fastapi import APIRouter  # , Depends, HTTPException, Header


logger = logging.getLogger("ormatura")
logger.info('Router starting')
router = APIRouter(prefix="", tags=["Status"])


@router.get("/", response_model={"Status": "Server is running"})
def read_root():
    return {"Status": "Server is running"}


@router.get("/health", response_model={"status": "ok"})
def health_check():
    return {"status": "ok"}
