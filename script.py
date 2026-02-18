from src.app.routers.auth.hashing_pass import pwd_context
import sqlite3
import random
import string

db_path = "DATABASE_MESSENGER/messenger.db"
user_id = input()


def generate_random_word(length=12):
    characters = string.ascii_letters + string.digits + string.punctuation
    random_string = ''.join(random.choice(characters) for i in range(length))
    return random_string


new_password = generate_random_word(10)
print(new_password)
new_hash = pwd_context.hash(new_password)

conn = sqlite3.connect(db_path)
cur = conn.cursor()

cur.execute(
    "UPDATE users SET hashed_password = ? WHERE id = ?",
    (new_hash, user_id)
)

conn.commit()
conn.close()

print("Пароль сброшен")
