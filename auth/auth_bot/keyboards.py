from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
import asyncio
from emoji import emojize
def polkonf_pravilapolz():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[

                [InlineKeyboardButton(text=emojize("Политика Конфиденциальности:horse_racing:"), url="https://www.mos.ru/")],
                [InlineKeyboardButton(text="Правила Пользования", url="https://www.mos.ru/")],
                [InlineKeyboardButton(text="Подтвердить", callback_data="agree")]
        ]
    )
    return keyboard

def menu():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
                [InlineKeyboardButton(text="Аккаунт", callback_data="account")],
                [InlineKeyboardButton(text="Поддержка", callback_data="support")]
        ]
    )
    return keyboard
def noaccount():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
                [InlineKeyboardButton(text="Создать Аккаунт", callback_data="reg")]
        ]
    )
    return keyboard
def yesaccount():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
                [InlineKeyboardButton(text="Изменить Ник", callback_data="changelogin")],
                [InlineKeyboardButton(text="Изменить Пароль", callback_data="changepassword")]
        ]
    )
    return keyboard


def nazadtomenu():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
                [InlineKeyboardButton(text="Назад", callback_data="back")]
        ]
    )
    return keyboard
