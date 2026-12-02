from src.app.routers.jwt.last_seen import get_current_user_and_update_last_seen
from fastapi import Depends, HTTPException, APIRouter  # , Header
from fastapi.security import HTTPBearer
from sqlalchemy.ext.asyncio import AsyncSession
from src.app.routers.messages.templates.schemas import MessageResponse
from src.app.databases import models
from src.app.databases.dependencies import get_db


router = APIRouter()
security = HTTPBearer()


@router.delete("/{message_id}", response_model=MessageResponse)
async def delete_message(
    message_id: str,
    user=Depends(get_current_user_and_update_last_seen),
    db: AsyncSession = Depends(get_db)
):

    if not user:
        raise HTTPException(status_code=401, detail="Invalid token")

    msg = await db.get(models.Message, message_id)

    if not msg:
        raise HTTPException(status_code=404, detail="Message not found")

    if msg.sender_id != user.id and msg.receiver_id != user.id:
        raise HTTPException(status_code=403, detail="Not allowed to delete this message")

    await db.delete(msg)
    await db.commit()

    return msg

