from telegram import Update
from telegram.ext import (
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
    ConversationHandler,
    MessageHandler,
    filters,
)

from bot.keyboards import confirm_keyboard, main_menu_keyboard, source_keyboard
from bot.middleware import whitelist_only
from keitaro.users import create_user
from utils.password import generate_password

STATE_LOGIN, STATE_SOURCE, STATE_WEBMASTER_ID, STATE_CONFIRM = range(4)


@whitelist_only
async def cmd_start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Главное меню:",
        reply_markup=main_menu_keyboard(),
    )


@whitelist_only
async def menu_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    query = update.callback_query
    await query.answer()

    if query.data == "create_user":
        await query.edit_message_text("Введите логин нового пользователя:")
        return STATE_LOGIN

    return ConversationHandler.END


async def state_login(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    context.user_data["login"] = update.message.text.strip()
    await update.message.reply_text(
        "Выберите источник (source):",
        reply_markup=source_keyboard(),
    )
    return STATE_SOURCE


async def state_source(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    query = update.callback_query
    await query.answer()

    source_map = {
        "source_skak": "skak",
        "source_partners": "partners",
        "source_skak_and_partners": "skak_and_partners",
    }
    context.user_data["source"] = source_map[query.data]
    await query.edit_message_text("Введите Webmaster ID:")
    return STATE_WEBMASTER_ID


async def state_webmaster_id(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    context.user_data["webmaster_id"] = update.message.text.strip()
    context.user_data["password"] = generate_password()

    data = context.user_data
    summary = (
        "Проверьте данные:\n\n"
        f"Логин: <code>{data['login']}</code>\n"
        f"Source: <code>{data['source']}</code>\n"
        f"Webmaster ID: <code>{data['webmaster_id']}</code>\n"
        f"Пароль: <code>{data['password']}</code>"
    )
    await update.message.reply_text(
        summary,
        parse_mode="HTML",
        reply_markup=confirm_keyboard(),
    )
    return STATE_CONFIRM


async def state_confirm(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    query = update.callback_query
    await query.answer()

    if query.data == "cancel":
        await query.edit_message_text("Отменено. Возврат в меню.", reply_markup=main_menu_keyboard())
        return ConversationHandler.END

    data = context.user_data
    tg_username = f"@{query.from_user.username}" if query.from_user.username else str(query.from_user.id)

    await query.edit_message_text("Создаю пользователя...")

    try:
        result = await create_user(
            login=data["login"],
            password=data["password"],
            source=data["source"],
            username=tg_username,
        )
        await query.message.reply_text(
            f"Пользователь создан.\nID: <code>{result.get('id', '—')}</code>",
            parse_mode="HTML",
            reply_markup=main_menu_keyboard(),
        )
    except Exception as e:
        await query.message.reply_text(
            f"Ошибка при создании пользователя:\n<code>{e}</code>",
            parse_mode="HTML",
            reply_markup=main_menu_keyboard(),
        )

    return ConversationHandler.END


async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    await update.message.reply_text("Отменено.", reply_markup=main_menu_keyboard())
    return ConversationHandler.END


def get_user_conversation_handler() -> ConversationHandler:
    return ConversationHandler(
        entry_points=[
            CommandHandler("start", cmd_start),
            CallbackQueryHandler(menu_callback, pattern="^create_user$"),
        ],
        states={
            STATE_LOGIN: [MessageHandler(filters.TEXT & ~filters.COMMAND, state_login)],
            STATE_SOURCE: [CallbackQueryHandler(state_source, pattern="^source_")],
            STATE_WEBMASTER_ID: [MessageHandler(filters.TEXT & ~filters.COMMAND, state_webmaster_id)],
            STATE_CONFIRM: [CallbackQueryHandler(state_confirm, pattern="^(confirm|cancel)$")],
        },
        fallbacks=[CommandHandler("cancel", cancel)],
        per_message=False,
    )
