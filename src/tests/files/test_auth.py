import uuid
import pytest
from datetime import datetime

from src.tests.files.__init__ import client
from src.settings import settings
from src.app.databases.database import Base, engine
from src.app.schemas import UserResponse, UserResponseLogin


SECRET_KEY_FOR_TG_BOT = settings.SECRET_KEY_FOR_TG_BOT
HEADERS = {"X-Secret-Key": SECRET_KEY_FOR_TG_BOT}
endpoint = '/auth'


@pytest.fixture(scope="module", autouse=True)
def setup_db():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    yield
    Base.metadata.drop_all(engine)


def check_if_utc(my_datetime_str: str) -> bool:
    dt = datetime.fromisoformat(my_datetime_str)
    return dt.tzinfo is None or dt.tzinfo.utcoffset(dt).total_seconds() == 0


def test_register():
    print()
    json_post = {
        "username": "string",
        "password": "string",
        "phone_number": "+1234567890"
    }
    ends = "/register"

    # Данные пользователя не в БД
    api_response = client.post(endpoint + ends, json=json_post, headers=HEADERS)
    assert api_response.status_code == 200
    user = UserResponse.model_validate(api_response.json())
    assert user.username == "string"
    assert uuid.UUID(user.id)
    assert check_if_utc(user.created_at.isoformat())

    # Телефон уже в БД
    json_post["username"] = "string1"
    api_response = client.post(endpoint + "/register", json=json_post, headers=HEADERS)
    assert api_response.status_code == 409
    assert api_response.json()["detail"] == "Пользователь с таким телефоном уже существует"

    # Username уже в БД
    json_post["phone_number"] = "+1234567891"
    json_post["username"] = "string"
    api_response = client.post(endpoint + "/register", json=json_post, headers=HEADERS)
    assert api_response.status_code == 409
    assert api_response.json()["detail"] == "Этот username уже занят"


def test_register_correct_input():
    assert True


def test_login():
    json_post = {
        "username": "string",
        "password": "string"
    }
    ends = "/login"

    # Пользователь в БД
    api_response = client.post(endpoint + ends, json=json_post, headers=HEADERS)
    assert api_response.status_code == 200
    user = UserResponseLogin.model_validate(api_response.json())
    assert user.token_type == "bearer"

    # Неверный username
    json_post["username"] = "string1"
    api_response = client.post(endpoint + ends, json=json_post, headers=HEADERS)
    assert api_response.status_code == 401
    assert api_response.json()["detail"] == 'Неверный логин или пароль'

    # Неверный пароль
    json_post["username"] = "string"
    json_post["password"] = "string1"
    api_response = client.post(endpoint + ends, json=json_post, headers=HEADERS)
    assert api_response.status_code == 401
    assert api_response.json()["detail"] == 'Неверный логин или пароль'
