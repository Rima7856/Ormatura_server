import sqlite3

DB_PATH = "DATABASE_MESSENGER/messenger.db"


def get_users(cursor):
    cursor.execute("SELECT id, username, phone_number FROM users")
    return cursor.fetchall()


def update_username(cursor, user_id, new_username):
    cursor.execute(
        "UPDATE users SET username = ? WHERE id = ?",
        (new_username, user_id)
    )


def main():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    users = get_users(cursor)

    if not users:
        print("Пользователей нет.")
        return

    print("\nСписок пользователей:\n")
    for i, user in enumerate(users, start=1):
        print(f"{i}. ID: {user[0]} | Username: {user[1]} | Phone: {user[2]}")

    try:
        choice = int(input("\nВыбери номер пользователя: "))
        selected_user = users[choice - 1]
    except (ValueError, IndexError):
        print("Неверный выбор.")
        return

    new_username = input("Введи новый username: ").strip()

    if not new_username:
        print("Username не может быть пустым.")
        return

    try:
        update_username(cursor, selected_user[0], new_username)
        conn.commit()
        print("Username обновлён.")
    except sqlite3.IntegrityError:
        print("Ошибка: такой username уже существует.")

    conn.close()


if __name__ == "__main__":
    main()
