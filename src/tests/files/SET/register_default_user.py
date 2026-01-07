from src.settings import settings
from src.tests.files.SET.__init__ import client

SECRET_KEY_FOR_TG_BOT = settings.SECRET_KEY_FOR_TG_BOT
HEADERS = {"X-Secret-Key": SECRET_KEY_FOR_TG_BOT}


def register_default_user(if_need_json: bool = False):
    print()
    json_post = {
        "username": "string",
        "password": "string",
        "phone_number": "+1234567890"
    }
    endpoint = "/auth/register"

    # Данные пользователя не в БД
    api_response = client.post(endpoint, json=json_post, headers=HEADERS)
    if if_need_json:
        return api_response, json_post
    else:
        return api_response
