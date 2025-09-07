from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
async def polkonf_pravilapolz():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[

                [InlineKeyboardButton(text="Политика Конфиденциальности", url="https://www.mos.ru/")],
                [InlineKeyboardButton(text="Правила Пользования", url="https://www.mos.ru/")],
                [InlineKeyboardButton(text="Согласен", callback_data="agree")]
        ]
    )
    return keyboard

async def menu():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
                [InlineKeyboardButton(text="Аккаунт", callback_data="account")],
                [InlineKeyboardButton(text="Поддержка", callback_data="support")]
        ]
    )
    return keyboard
async def noaccount():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
                [InlineKeyboardButton(text="Создать Аккаунт", callback_data="reg")]
        ]
    )
    return keyboard
async def yesaccount():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
                [InlineKeyboardButton(text="Изменить Ник", callback_data="changelogin")],
                [InlineKeyboardButton(text="Изменить Пароль", callback_data="changepassword")]
        ]
    )
    return keyboard


async def nazadtomenu():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
                [InlineKeyboardButton(text="Назад", callback_data="back")]
        ]
    )
    return keyboard
