import uuid


def create_id_f():
    user_id = uuid.uuid4()
    return str(user_id)
