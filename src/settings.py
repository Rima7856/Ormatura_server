from pydantic_settings import BaseSettings
import logging

import os
from dotenv import load_dotenv


logger = logging.getLogger("ormatura")


def get_config(get_tg: bool = False, get_token: bool = False):
    load_dotenv()
    config = {}

    if get_tg:
        val = os.getenv('SECRET_KEY_FOR_TG_BOT')
        if not val:
            logger.exception(
                "SECRET_KEY_FOR_TG_BOT is missing")
            raise ValueError("SECRET_KEY_FOR_TG_BOT is missing")
        config['tg_bot'] = val

    if get_token:
        val = os.getenv('SECRET_KEY_FOR_TOKEN')
        if not val:
            logger.exception(
                "SECRET_KEY_FOR_TOKEN is missing")
            raise ValueError("SECRET_KEY_FOR_TOKEN is missing")
        config['token'] = val

    return config


class Settings(BaseSettings):
    DEBUG: bool = True
    SECRET_KEY_FOR_TG_BOT: str = get_config(True)['tg_bot']
    SECRET_KEY_FOR_TOKEN: str = get_config(False, True)['token']


settings = Settings()
