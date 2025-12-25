import os
from dotenv import load_dotenv
def get_keys(flag_secret_key_for_tg_bot:bool = False, flag_secret_key_for_token:bool = False):
    load_dotenv()
    all_keys = []

    if flag_secret_key_for_tg_bot:
        secret_key_for_tg_bot = os.getenv('SECRET_KEY_FOR_TG_BOT')
        if secret_key_for_tg_bot is None:
            raise RuntimeError(
                "Ошибка: Переменная SECRET_KEY_FOR_TG_BOT не установлена! "
                "Проверьте наличие файла .env или системных переменных окружения."
            )
        all_keys.append(secret_key_for_tg_bot)
    if flag_secret_key_for_token:
        secret_key_for_token = os.getenv('SECRET_KEY_FOR_TOKEN')
        if secret_key_for_token is None:
            raise RuntimeError(
                "Ошибка: Переменная SECRET_KEY_FOR_TOKEN не установлена! "
                "Проверьте наличие файла .env или системных переменных окружения."
            )
        all_keys.append(secret_key_for_token)

    return all_keys