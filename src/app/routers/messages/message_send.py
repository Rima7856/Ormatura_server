import logging
# import datetime
from fastapi import APIRouter, Depends, HTTPException  # , Header
# from sqlalchemy.orm import Session

from src.app.routers.jwt.last_seen import get_current_user_and_update_last_seen
from src.app.routers.messages.templates.schemas import MessageResponse, MessageCreate
from src.app.databases import models
from src.app.databases.dependencies import get_db
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

# from src.app.routers.messages.my import get_my_messages
# from src.app.routers.messages.conversation import get_conversation

router = APIRouter()

logger = logging.getLogger("ormatura")
logger.info('Router starting')


@router.post("/", response_model=MessageResponse)
async def send_message(
    message: MessageCreate,
    user=Depends(get_current_user_and_update_last_seen),
    db: AsyncSession = Depends(get_db)
):
    if not user:
        raise HTTPException(status_code=401, detail="Invalid token")

    result = await db.execute(select(models.User).where(models.User.id == message.receiver_id))
    receiver = result.scalar_one_or_none()

    if not receiver:
        raise HTTPException(status_code=404, detail="Receiver not found")

    msg = models.Message(
        content=message.content.strip(),
        sender_id=user.id,
        receiver_id=message.receiver_id
    )
    db.add(msg)
    await db.commit()
    await db.refresh(msg)

    return msg
