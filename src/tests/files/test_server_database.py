import uuid
import pytest
from datetime import datetime

from src.tests.files.SET import client
from src.settings import settings
from src.app.databases.database import Base, engine
from src.app.schemas import UserResponse  # , UserResponseLogin
from src.tests.files.SET.register_default_user import register_default_user


# --------------------
# DB
# --------------------

@pytest.fixture(scope="module", autouse=True)
def setup_db():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    yield
    Base.metadata.drop_all(engine)


@pytest.fixture(scope="module")
def default_headers():
    return {"X-Secret-Key": settings.SECRET_KEY_FOR_TG_BOT}


def check_if_utc(my_datetime_str: str) -> bool:
    dt = datetime.fromisoformat(my_datetime_str)
    return dt.tzinfo is None or dt.tzinfo.utcoffset(dt).total_seconds() == 0


# --------------------
# USERS + TOKENS
# --------------------

@pytest.fixture(scope="module")
def users(default_headers):
    # первый пользователь
    resp1, json_post = register_default_user(True)
    assert resp1.status_code == 200
    user1 = UserResponse.model_validate(resp1.json())

    # второй пользователь (другой username + phone)
    json_post2 = json_post.copy()
    json_post2["username"] = "string_user_2"
    json_post2["phone_number"] = "+1234567899"

    resp2 = client.post("/auth/register", json=json_post2, headers=default_headers)
    assert resp2.status_code == 200
    user2 = UserResponse.model_validate(resp2.json())

    return {
        "user1": user1,
        "user2": user2,
        "password": "string",
        "phone": json_post["phone_number"],
    }


@pytest.fixture(scope="module")
def tokens(users, default_headers):
    def login(username: str):
        resp = client.post(
            "/auth/login",
            json={"username": username, "password": users["password"]},
            headers=default_headers
        )
        assert resp.status_code == 200
        return resp.json()["access_token"]

    return {
        "user1": login(users["user1"].username),
        "user2": login(users["user2"].username),
    }


# --------------------
# /auth
# --------------------

def test_register_first_user(users):
    u = users["user1"]
    assert u.username == "string"
    assert uuid.UUID(u.id)
    assert check_if_utc(u.created_at.isoformat())


def test_register_second_user(users):
    u = users["user2"]
    assert u.username == "string_user_2"
    assert uuid.UUID(u.id)


def test_register_phone_already_exists(users, default_headers):
    resp = client.post(
        "/auth/register",
        json={
            "username": "new_user",
            "password": "string",
            "phone_number": users["phone"],
        },
        headers=default_headers
    )
    assert resp.status_code == 409


def test_register_username_already_exists(users, default_headers):
    resp = client.post(
        "/auth/register",
        json={
            "username": users["user1"].username,
            "password": "string",
            "phone_number": "+1234567899"
        },
        headers=default_headers
    )
    assert resp.status_code == 409


def test_login_token_success(tokens):
    assert tokens["user1"]
    assert tokens["user2"]


def test_login_wrong_username(default_headers):
    resp = client.post(
        "/auth/login",
        json={"username": "wrong", "password": "string"},
        headers=default_headers
    )
    assert resp.status_code == 401


def test_login_wrong_password(default_headers):
    resp = client.post(
        "/auth/login",
        json={"username": "string", "password": "wrong"},
        headers=default_headers
    )
    assert resp.status_code == 401


# --------------------
# /users
# --------------------

def test_get_users_info(users):
    resp = client.get("/users")
    assert resp.status_code == 200
    data = resp.json()["data"]
    assert len(data) == 2


def test_user_in_db(users, default_headers):
    resp = client.get(
        "/users/user_in_db",
        headers={"X-Phone-Number": users["phone"], **default_headers}
    )
    assert resp.status_code == 200
    assert resp.json()["user_in_db"]


# --------------------
# /messages
# --------------------

def test_send_message(users, tokens):
    headers = {
        "Authorization": f"Bearer {tokens['user1']}"
    }

    resp = client.post(
        "/messages/",
        headers=headers,
        json={
            "content": "Привет",
            "receiver_id": users["user2"].id
        }
    )
    assert resp.status_code == 200


def test_send_message_invalid_token(users, tokens):
    headers = {
        "Authorization": f"Bearer {tokens['user1']}1"
    }

    resp = client.post(
        "/messages/",
        headers=headers,
        json={
            "content": "Привет",
            "receiver_id": users["user2"].id
        }
    )
    assert resp.status_code == 401
    assert resp.json()["detail"] == "Invalid token"


def test_send_message_receiver_not_found(users, tokens):
    headers = {
        "Authorization": f"Bearer {tokens['user1']}"
    }
    resp = client.post(
        "/messages/",
        headers=headers,
        json={
            "content": "Привет",
            "receiver_id": f'{users["user2"].id}1'
        }
    )
    assert resp.status_code == 404
    assert resp.json()["detail"] == "Receiver not found"


def test_my_messages(tokens):
    headers = {
        "Authorization": f"Bearer {tokens['user1']}"
    }

    resp = client.get(
        "/messages/my",
        headers=headers)

    assert resp.status_code == 200
    assert any(m["content"] == "Привет" for m in resp.json()["data"])


def test_my_messages_invalid_token(users, tokens):
    headers = {
        "Authorization": f"Bearer {tokens['user1']}1"
    }

    resp = client.get(
        "/messages/my",
        headers=headers)

    assert resp.status_code == 401
    assert resp.json()["detail"] == "Invalid token"


def test_conversation(users, tokens):
    headers = {
        "Authorization": f"Bearer {tokens['user1']}"
    }

    resp = client.get(
        f"/messages/conversation/{users['user2'].id}",
        headers=headers)

    assert resp.status_code == 200
    any(m["content"] == "Привет" for m in resp.json()["data"])


def test_conversation_invalid_token(users, tokens):
    headers = {
        "Authorization": f"Bearer {tokens['user1']}1"
    }

    resp = client.get(
        f"/messages/conversation/{users['user2'].id}",
        headers=headers)

    assert resp.status_code == 401
    assert resp.json()["detail"] == "Invalid token"


def test_conversation_user_not_found(users, tokens):
    headers = {
        "Authorization": f"Bearer {tokens['user1']}"
    }

    resp = client.get(
        f"/messages/conversation/{users['user2'].id}1",
        headers=headers)

    assert resp.status_code == 404
    assert resp.json()["detail"] == "User not found"


def test_third_user_cannot_see_others_messages(default_headers, users, tokens):
    # Регистрируем третьего пользователя
    json_post3 = {
        "username": "string_user_3",
        "password": "string",
        "phone_number": "+1234567898"
    }
    resp3 = client.post("/auth/register", json=json_post3, headers=default_headers)
    assert resp3.status_code == 200
    UserResponse.model_validate(resp3.json())

    # Логиним третьего пользователя
    resp_login = client.post(
        "/auth/login",
        json={"username": "string_user_3", "password": "string"},
        headers=default_headers
    )
    assert resp_login.status_code == 200
    token3 = resp_login.json()["access_token"]
    headers3 = {"Authorization": f"Bearer {token3}"}

    # Пытаемся получить сообщения user1
    resp_my = client.get("/messages/my", headers=headers3)
    assert resp_my.status_code == 200
    assert len(resp_my.json()["data"]) == 0  # ничего не должно быть

    # Пытаемся получить переписку user1 и user2
    resp_conv = client.get(f"/messages/conversation/{users['user2'].id}", headers=headers3)
    assert resp_conv.status_code == 200
    assert len(resp_conv.json()["data"]) == 0  # ничего не должно быть
