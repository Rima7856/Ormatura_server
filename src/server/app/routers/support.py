import logging

from src.server.app.schemas import Support
from fastapi import APIRouter, HTTPException, Header
from datetime import datetime
from src.settings import get_config


logger = logging.getLogger("ormatura")
logger.info('Router starting')

data = get_config(True, True)

SECRET_KEY_FOR_TG_BOT, SECRET_KEY_FOR_TOKEN = data.get('tg_bot'), data.get('token')

router = APIRouter(prefix="/support", tags=["Support"])


def save_suggestion(user_id: int,
                    username: str,
                    user_first_ser_names: str,
                    text: str,
                    filename: str = "DATABASE_MESSENGER/questions_from_id_user"
                    ):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(filename, "a", encoding="utf-8") as file:
        file.write(f"[{timestamp}] User @{username} {user_first_ser_names} id({user_id}) ----  {text}\n")


@router.post("/", response_model=Support)
def supping_you(user: Support,
                secret_key: str = Header(None, alias="X-Secret-Key")
                ) -> Support:

    if SECRET_KEY_FOR_TG_BOT != secret_key:
        raise HTTPException(status_code=403, detail='Forbideden')
    user_id, username, user_first_ser_names, text = user.user_id, user.username, user.user_first_ser_names, user.text

    save_suggestion(user_id, username, user_first_ser_names, text)

    return user
