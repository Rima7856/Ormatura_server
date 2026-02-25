import requests

# === НАСТРОЙКИ ===
BOT_TOKEN = ""

# список пользователей (telegram_id, username, новый_username)
USERS = [
    (6293435075, '1', '12345678')
]

# =================


def send_message(chat_id, text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": text
    }
    response = requests.post(url, json=payload)
    return response.json()


def main():
    for chat_id, old_username, new_username in USERS:
        message = (
            f"Ваш username был изменён.\n\n"
            f"Старый: {old_username}\n"
            f"Новый: {new_username}"
        )

        result = send_message(chat_id, message)

        if result.get("ok"):
            print(f"[OK] Сообщение отправлено {old_username}")
        else:
            print(f"[ERROR] {old_username}: {result}")


if __name__ == "__main__":
    main()
