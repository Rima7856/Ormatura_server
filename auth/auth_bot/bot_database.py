#from auth.create_id import create_id_f

from passlib.context import CryptContext
from auth.registration import register_user

# Импортируем из вашего существующего файла
from databases.database import SessionLocal  # ваша сессия БД
from databases.models import User  # ваши модели
from databases.create_tables import create_tables

create_tables()

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

db = SessionLocal()

'''Пользователь в БД'''
def user_in_db(user_id: int) -> bool:
    try:
        user = db.query(User).filter(User.user_id_tg_bot == user_id).first()
        return user is not None
    finally:
        db.close()

"""Регистрирует пользователя в БД"""


def register_user_tg_bot(user_id: int, username: str, password: str) -> tuple[bool, str]:
    """Возвращает: (успех, сообщение, данные)"""
    success, message_text, user_data = register_user(db, user_id, username, password)

    return success, message_text

#Написать ф-ии для изменения пароля и юзернейма




# def register_user(user_id: int, username: str, password: str) -> Tuple[bool, str]:
#     """Регистрирует пользователя в БД"""
#     try:
#         async with aiohttp.ClientSession() as session:
#             data = {
#                 "user_id_tg_bot": user_id,
#                 "username": username,
#                 "password": password
#             }
#
#             async with session.post(
#                     f"{API_BASE_URL}/auth/register",
#                     json=data,
#                     headers={"Content-Type": "application/json"}
#             ) as response:
#
#                 if response.status == 200:
#                     return True, "Регистрация успешна!"
#                 else:
#                     # Пытаемся получить JSON ошибки
#                     try:
#                         error_data = await response.json()
#                         error_msg = error_data.get('detail', 'Ошибка регистрации')
#                     except:
#                         # Если не JSON, читаем как текст
#                         error_text = await response.text()
#                         error_msg = f"Ошибка сервера: {error_text}"
#
#                     return False, error_msg
#
#     except Exception as e:
#         return False, f"Ошибка соединения: {e}"
# """Обновляет username пользователя"""
# async def update_username(user_id: int, new_username: str) -> Tuple[bool, str]:
#
#     try:
#         async with aiohttp.ClientSession() as session:
#             data = {"username": new_username}
#             async with session.put(f"{API_BASE_URL}/auth/user/{user_id}/username", json=data) as response:
#                 if response.status == 200:
#                     return True, "Никнейм успешно изменен!"
#                 else:
#                     error_data = await response.json()
#                     return False, error_data.get('detail', 'Ошибка изменения')
#     except Exception as e:
#         return False, f"Ошибка соединения: {e}"
#
# """Получает данные пользователя по Telegram ID"""
# async def get_user_by_tg_id(user_id: int) -> Optional[dict]:
#
#     try:
#         async with aiohttp.ClientSession() as session:
#             async with session.get(f"{API_BASE_URL}/auth/user/{user_id}") as response:
#                 if response.status == 200:
#                     return await response.json()
#                 return None
#     except Exception as e:
#         print(f"Error getting user: {e}")
#         return None
#
# """Обновляет пароль пользователя"""
# async def update_password(user_id: int, new_password: str) -> Tuple[bool, str]:
#
#     try:
#         async with aiohttp.ClientSession() as session:
#             data = {"password": new_password}
#             async with session.put(f"{API_BASE_URL}/auth/user/{user_id}/password", json=data) as response:
#                 if response.status == 200:
#                     return True, "Пароль успешно изменен!"
#                 else:
#                     error_data = await response.json()
#                     return False, error_data.get('detail', 'Ошибка изменения')
#     except Exception as e:
#         return False, f"Ошибка соединения: {e}"
