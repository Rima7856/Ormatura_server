import os
from dotenv import load_dotenv

def get_config(get_tg: bool = False, get_token: bool = False):
    load_dotenv()
    config = {}

    if get_tg:
        val = os.getenv('SECRET_KEY_FOR_TG_BOT')
        if not val:
            raise ValueError("SECRET_KEY_FOR_TG_BOT is missing")
        config['tg_bot'] = val

    if get_token:
        val = os.getenv('SECRET_KEY_FOR_TOKEN')
        if not val:
            raise ValueError("SECRET_KEY_FOR_TOKEN is missing")
        config['token'] = val

    return config

# Использование:
data = get_config(True,True)
# Даже если мы запросили только один ключ, мы обращаемся к нему по имени
print(data.get('tg_bot'), data.get('token'))
