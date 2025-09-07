from aiogram import Dispatcher, Bot, types
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command



from keyboards import polkonf_pravilapolz,menu,noaccount,yesaccount


import asyncio
bot=Bot(token='')
dp=Dispatcher()
@dp.message(Command('start'))
async def start_handler(message:Message):
    await message.answer('Нажимая на кнопку "Подтвердить" вы соглашаетесь с политикой конфиденциальности и правилами пользованиями ТГ-бота', reply_markup=polkonf_pravilapolz())


@dp.callback_query()
async def test_inline_k(callback:CallbackQuery):
    if callback.data=='agree':
        #функция,которая добавляет в БД : АЙДИ ПОЛЬЗОВАТЕЛЯ, ФЛАЖОК TRUE НА СОГЛАСИЕ С ПОЛ. КОНФ. И ПРАВИЛАМИ ПОЛЗ.
        await callback.message.edit_text('Меню', reply_markup=await menu())
    elif callback.data=='account':
        #проверка на наличие аккаунта в БД у пользователя
        if True:
            await callback.message.edit_text('У Вас ещё нет аккаунта', reply_markup=await noaccount())
        else:
            await callback.message.edit_text('Предложи идею/задай вопрос', reply_markup=await yesaccount())
    elif callback.data=='support':
        await callback.message.edit_text('Сообщи об ошибке')
    elif callback.data=='reg':
        await callback.answer('Введите ник и пароль в формате: [НИК][ПРОБЕЛ][ПАРОЛЬ]')
        #бот собирает сообщение пользваотеля,после чего разделяет его split и добаляет в бд
    elif callback.data=='changelogin':
        await callback.message.edit_text('Введите новый никнейм')
        # бот собирает сообщение пользваотеля,после чего изменяет его ник в бд
    elif callback.data=='changepassword':
        await callback.message.edit_text('Введите новый пароль')
        # бот собирает сообщение пользваотеля,после чего изменяет его пароль в бд

async def main():
    await dp.start_polling(bot)
if __name__ == "__main__":
    asyncio.run(main())
