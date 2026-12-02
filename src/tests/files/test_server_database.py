import uuid
import asyncio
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
    async def init_db():
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.drop_all)
            await conn.run_sync(Base.metadata.create_all)

    asyncio.run(init_db())
    yield
    async def cleanup_db():
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.drop_all)
    asyncio.run(cleanup_db())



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


def test_last_seen_exists_on_register(users):
    u = users["user1"]

    assert u.last_seen is not None
    assert check_if_utc(u.last_seen.isoformat())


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
        json={"username": "string", "password": "wrong_"},
        headers=default_headers
    )
    assert resp.status_code == 401


def test_last_seen_updated_after_login(users, default_headers):
    # логинимся первый раз
    resp1 = client.post(
        "/auth/login",
        json={"username": users["user1"].username, "password": users["password"]},
        headers=default_headers
    )
    assert resp1.status_code == 200

    # получаем профиль
    token = resp1.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    resp_me_1 = client.get("/settings/me", headers=headers)
    assert resp_me_1.status_code == 200
    last_seen_1 = datetime.fromisoformat(resp_me_1.json()["last_seen"])

    # небольшая пауза (чтобы точно было отличие)
    import time
    time.sleep(1)

    # логинимся ещё раз
    resp2 = client.post(
        "/auth/login",
        json={"username": users["user1"].username, "password": users["password"]},
        headers=default_headers
    )
    assert resp2.status_code == 200

    token2 = resp2.json()["access_token"]
    headers2 = {"Authorization": f"Bearer {token2}"}

    resp_me_2 = client.get("/settings/me", headers=headers2)
    assert resp_me_2.status_code == 200
    last_seen_2 = datetime.fromisoformat(resp_me_2.json()["last_seen"])

    assert last_seen_2 >= last_seen_1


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
        "/users/info/user_in_db",
        headers={"X-Phone-Number": users["phone"], **default_headers}
    )
    assert resp.status_code == 200
    assert resp.json()["user_in_db"]

# --------------------
# /users/info/id
# --------------------


def test_get_user_by_id_success(users):
    """
    Проверяем получение пользователя по id
    """
    user_id = users["user1"].id
    resp = client.get(f"/users/info/id?user_id={user_id}")
    assert resp.status_code == 200

    data = resp.json()["user"]
    assert data["id"] == user_id
    assert data["username"] == users["user1"].username
    assert data["avatar_url"] is None
    assert "created_at" in data
    assert "last_seen" in data


def test_get_user_by_id_not_found():
    """
    Проверяем, что при несуществующем id возвращается 404
    """
    fake_id = "00000000-0000-0000-0000-000000000000"
    resp = client.get(f"/users/info/id?user_id={fake_id}")
    assert resp.status_code == 404
    assert resp.json()["detail"] == "User not found"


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
        "/messages/conversation/my",
        headers=headers)

    assert resp.status_code == 200
    assert any(
        m["content"] == "Привет"
        for m in resp.json()["data"]
    )

def test_my_messages_invalid_token(users, tokens):
    headers = {
        "Authorization": f"Bearer {tokens['user1']}1"
    }

    resp = client.get(
        "/messages/conversation/my",
        headers=headers)

    assert resp.status_code == 401
    assert resp.json()["detail"] == "Invalid token"


def test_last_seen_updated_after_authorized_request(users, tokens):
    headers = {
        "Authorization": f"Bearer {tokens['user1']}"
    }

    resp_me_1 = client.get("/settings/me", headers=headers)
    last_seen_1 = datetime.fromisoformat(resp_me_1.json()["last_seen"])

    import time
    time.sleep(1)

    # любой авторизованный запрос
    resp_messages = client.get("/messages/conversation/my", headers=headers)
    assert resp_messages.status_code == 200

    resp_me_2 = client.get("/settings/me", headers=headers)
    last_seen_2 = datetime.fromisoformat(resp_me_2.json()["last_seen"])

    assert last_seen_2 >= last_seen_1


def test_last_seen_not_updated_without_auth(users):
    resp = client.get("/settings/me")
    assert resp.status_code == 403 or resp.status_code == 401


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

    assert resp.status_code == 422
    data = resp.json()
    assert "detail" in data
    assert isinstance(data["detail"], list)
    assert data["detail"][0]["loc"] == ["path", "other_user_id"]
    assert data["detail"][0]["type"] == "uuid_parsing"
    resp = client.get(
        f"/messages/conversation/{users['user2'].id[:-6]}123456",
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
    resp_my = client.get("/messages/conversation/my", headers=headers3)
    assert resp_my.status_code == 200
    assert len(resp_my.json()["data"]) == 0  # ничего не должно быть

    # Пытаемся получить переписку user1 и user2
    resp_conv = client.get(f"/messages/conversation/{users['user2'].id}", headers=headers3)
    assert resp_conv.status_code == 200
    assert len(resp_conv.json()["data"]) == 0  # ничего не должно быть


def test_delete_own_message(users, tokens):
    headers = {"Authorization": f"Bearer {tokens['user1']}"}

    # создаем новое сообщение
    resp_send = client.post(
        "/messages/",
        headers=headers,
        json={"content": "To delete", "receiver_id": users["user2"].id}
    )
    assert resp_send.status_code == 200
    message_id = resp_send.json()["id"]

    # удаляем сообщение
    resp_del = client.delete(f"/messages/{message_id}", headers=headers)
    assert resp_del.status_code == 200
    assert resp_del.json()["id"] == message_id


def test_delete_other_users_message(users, tokens):
    headers = {"Authorization": f"Bearer {tokens['user2']}"}

    # пытаемся удалить сообщение, которое отправил user1
    resp = client.delete(f"/messages/{uuid.uuid4()}", headers=headers)  # подставляем случайный чужой ID
    assert resp.status_code in [403, 404]  # Forbidden или Not Found
    assert "detail" in resp.json()


def test_delete_message_invalid_id(users, tokens):
    headers = {"Authorization": f"Bearer {tokens['user1']}"}
    resp = client.delete("/messages/invalid_uuid", headers=headers)
    assert resp.status_code == 404  # корректно ожидаем 404
    headers = {"Authorization": f"Bearer {tokens['user1']}"}
    resp = client.delete("/messages/invalid_uuid", headers=headers)
    assert resp.status_code == 404  # теперь ожидаем 404


def test_send_empty_message(users, tokens):
    headers = {"Authorization": f"Bearer {tokens['user1']}"}
    resp = client.post("/messages/", headers=headers, json={"content": "", "receiver_id": users["user2"].id})
    assert resp.status_code == 422


def test_send_message_too_long(users, tokens):
    headers = {"Authorization": f"Bearer {tokens['user1']}"}
    resp = client.post(
        "/messages/",
        headers=headers,
        json={"content": "x"*501, "receiver_id": users["user2"].id}
    )
    assert resp.status_code == 422


# --------------------
# /chats
# --------------------


def test_chats_after_message(users, tokens):
    headers = {"Authorization": f"Bearer {tokens['user1']}"}
    resp = client.get("/chats/", headers=headers)
    assert resp.status_code == 200
    data = resp.json()["data"]
    # проверяем, что чат с user2 есть
    assert any(chat["id"] == users["user2"].id for chat in data)
    headers = {"Authorization": f"Bearer {tokens['user1']}"}
    resp = client.get("/chats/", headers=headers)
    assert resp.status_code == 200
    data = resp.json()["data"]
    assert any(chat["id"] == users["user2"].id for chat in data)
    """
    user1 отправил сообщение user2 → у user1 должен быть чат с user2
    """
    headers = {
        "Authorization": f"Bearer {tokens['user1']}"
    }

    resp = client.get("/chats/", headers=headers)
    assert resp.status_code == 200

    data = resp.json()["data"]
    assert len(data) == 1

    chat = data[0]
    assert chat["id"] == users["user2"].id
    assert chat["username"] == users["user2"].username


def test_chats_visible_for_receiver(users, tokens):
    """
    user2 тоже должен видеть чат с user1
    """
    headers = {
        "Authorization": f"Bearer {tokens['user2']}"
    }

    resp = client.get("/chats/", headers=headers)
    assert resp.status_code == 200

    data = resp.json()["data"]
    assert len(data) == 1

    chat = data[0]
    assert chat["id"] == users["user1"].id
    assert chat["username"] == users["user1"].username


def test_chats_invalid_token(tokens):
    headers = {
        "Authorization": f"Bearer {tokens['user1']}1"
    }

    resp = client.get("/chats/", headers=headers)
    assert resp.status_code == 401
    assert resp.json()["detail"] == "Invalid token"


def test_chats_empty_for_new_user(default_headers):
    """
    Новый пользователь без сообщений → пустой список чатов
    """
    # регистрируем
    json_post = {
        "username": "no_chats_user",
        "password": "string",
        "phone_number": "+1234567000"
    }
    resp = client.post("/auth/register", json=json_post, headers=default_headers)
    assert resp.status_code == 200

    # логинимся
    resp_login = client.post(
        "/auth/login",
        json={"username": "no_chats_user", "password": "string"},
        headers=default_headers
    )
    assert resp_login.status_code == 200
    token = resp_login.json()["access_token"]

    headers = {"Authorization": f"Bearer {token}"}

    resp_chats = client.get("/chats/", headers=headers)
    assert resp_chats.status_code == 200
    assert resp_chats.json()["data"] == []


# --------------------
# /support
# --------------------

def test_support_success(default_headers):
    payload = {
        "user_id": 1,
        "username": "test_user",
        "user_first_ser_names": "Test User",
        "text": "Помогите, пожалуйста"
    }

    resp = client.post(
        "/support/",
        json=payload,
        headers=default_headers
    )

    assert resp.status_code == 200
    data = resp.json()

    assert data["user_id"] == payload["user_id"]
    assert data["username"] == payload["username"]
    assert data["user_first_ser_names"] == payload["user_first_ser_names"]
    assert data["text"] == payload["text"]


def test_support_invalid_secret_key():
    payload = {
        "user_id": 1,
        "username": "test_user",
        "user_first_ser_names": "Test User",
        "text": "Помогите"
    }

    resp = client.post(
        "/support/",
        json=payload,
        headers={"X-Secret-Key": "WRONG_KEY"}
    )

    assert resp.status_code == 403
    assert resp.json()["detail"] == "Forbideden"


def test_support_without_secret_key():
    payload = {
        "user_id": 1,
        "username": "test_user",
        "user_first_ser_names": "Test User",
        "text": "Помогите"
    }

    resp = client.post(
        "/support/",
        json=payload
    )

    assert resp.status_code == 403
    assert resp.json()["detail"] == "Forbideden"


# --------------------
# /settings/me/username и /settings/me/password
# --------------------

def test_change_username_to_existing(users, tokens):
    headers = {"Authorization": f"Bearer {tokens['user1']}"}
    resp = client.patch("/settings/me/username", headers=headers, json={"username": users["user2"].username})
    assert resp.status_code == 400  # теперь ожидаем 400
    headers = {"Authorization": f"Bearer {tokens['user1']}"}
    resp = client.patch("/settings/me/username", headers=headers, json={"username": users["user2"].username})
    assert resp.status_code == 400  # теперь 400 вместо 409
    headers = {"Authorization": f"Bearer {tokens['user1']}"}
    # пытаемся сменить username на уже существующий (user2)
    resp = client.patch("/settings/me/username", headers=headers, json={"username": users["user2"].username})
    assert resp.status_code == 400  # Conflict
    assert "detail" in resp.json()


def test_change_password_success(users, tokens):
    headers = {"Authorization": f"Bearer {tokens['user1']}"}
    old_password = users["password"]
    new_password = "new_password_123"

    resp = client.patch(
        "/settings/me/password",
        headers=headers,
        json={"old_password": old_password, "new_password": new_password}
    )
    assert resp.status_code == 200

    # проверяем, что можно залогиниться с новым паролем
    resp_login = client.post(
        "/auth/login",
        headers={"X-Secret-Key": settings.SECRET_KEY_FOR_TG_BOT},
        json={"username": users["user1"].username, "password": new_password}
    )
    assert resp_login.status_code == 200
    assert "access_token" in resp_login.json()


def test_change_password_wrong_old(users, tokens):
    headers = {"Authorization": f"Bearer {tokens['user1']}"}
    resp = client.patch(
        "/settings/me/password",
        headers=headers,
        json={"old_password": "wrong_old", "new_password": "newpass"}
    )
    assert resp.status_code == 401  # Unauthorized
    assert "detail" in resp.json()
