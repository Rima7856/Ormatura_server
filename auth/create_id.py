import uuid
def create_id_f():
    # Генерация случайного UUID (версия 4)
    user_id = uuid.uuid4()
    return str(user_id)