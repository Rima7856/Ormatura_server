import logging
from fastapi import APIRouter  # , Depends, HTTPException, Header
from pydantic import BaseModel

logger = logging.getLogger("ormatura")
logger.info('Router starting')
router = APIRouter(prefix="", tags=["Status"])


class StatusResponse(BaseModel):
    Status: str


class HealthResponse(BaseModel):
    status: str


@router.get("/", response_model=StatusResponse)
async def read_root():
    return StatusResponse(Status="Server is running")


@router.get("/health", response_model=HealthResponse)
async def health_check():
    return HealthResponse(status="ok")
