import logging
import asyncio
from src.app.routers.support.templates.shemas import Support
from fastapi import APIRouter, HTTPException, Header
from datetime import datetime
from src.settings import settings
import os

SECRET_KEY_FOR_TG_BOT = settings.SECRET_KEY_FOR_TG_BOT

logger = logging.getLogger("ormatura")
logger.info('Router starting')

router = APIRouter(prefix="/support", tags=["Support"])


def save_suggestion(user_id: int,
                    username: str,
                    user_first_ser_names: str,
                    text: str,
                    filename: str = "DATABASE_MESSENGER/questions_from_id_user" if not settings.TESTING
                    else "DATABASE_MESSENGER_TEST/questions_from_id_user"
                    ):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    text = f"[{timestamp}] User @{username} {user_first_ser_names} id({user_id}) ----  {text}\n"
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with open(filename, "a", encoding="utf-8") as file:
        file.write(text)


@router.post("/", response_model=Support)
async def supping_you(user: Support,
                secret_key: str = Header(None, alias="X-Secret-Key")
                ) -> Support:

    if SECRET_KEY_FOR_TG_BOT != secret_key:
        raise HTTPException(status_code=403, detail='Forbideden')
    user_id, username, user_first_ser_names, text = user.user_id, user.username, user.user_first_ser_names, user.text

    await asyncio.to_thread(save_suggestion, user_id, username, user_first_ser_names, text)
    return user
