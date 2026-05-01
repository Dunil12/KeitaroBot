import logging
import os

from dotenv import load_dotenv
from telegram.ext import Application, CallbackQueryHandler

from bot.handlers.users import get_user_conversation_handler, menu_callback

load_dotenv()

logging.basicConfig(
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    level=logging.INFO,
)


def main() -> None:
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        raise RuntimeError("TELEGRAM_BOT_TOKEN не задан в .env")

    app = Application.builder().token(token).build()

    app.add_handler(get_user_conversation_handler())

    # Обработчик главного меню вне ConversationHandler (для повторного открытия меню)
    app.add_handler(CallbackQueryHandler(menu_callback, pattern="^create_user$"))

    logging.info("Бот запущен")
    app.run_polling()


if __name__ == "__main__":
    main()
