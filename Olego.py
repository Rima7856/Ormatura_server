import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# Включаем логирование
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

# Определяем функции обработчиков
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text('Привет! Я ваш бот.')

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(update.message.text)

async def send_message_to_group(context: ContextTypes.DEFAULT_TYPE) -> None:
    chat_id = -1002342291841  # ID вашей группы
    message = "Привет, группа! Это сообщение от бота."
    await context.bot.send_message(chat_id=chat_id, text=message)

async def main() -> None:
    application = ApplicationBuilder().token("6766218320: AAHzYCNRnTyxmNGq B6WSD-VWA88BUVdK_08").build()  # Ваш токен

    # Определяем команды и текстовые сообщения
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    # Запланируем отправку сообщения в группу через 10 секунд после запуска
    application.job_queue.run_once(send_message_to_group, when=10)

    # Запустите бота
    await application.run_polling()

# Запуск программы
if __name__ == '__main__':
    import asyncio
    
    # Проверяем, уже ли существует цикл событий
    try:
        asyncio.get_event_loop().run_until_complete(main())
    except RuntimeError:  # Если цикл уже запущен
        asyncio.run(main())