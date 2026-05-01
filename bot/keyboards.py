from telegram import InlineKeyboardButton, InlineKeyboardMarkup


def main_menu_keyboard() -> InlineKeyboardMarkup:
    keyboard = [
        [InlineKeyboardButton("👤 Создать пользователя", callback_data="create_user")],
    ]
    return InlineKeyboardMarkup(keyboard)


def source_keyboard() -> InlineKeyboardMarkup:
    keyboard = [
        [InlineKeyboardButton("skak", callback_data="source_skak")],
        [InlineKeyboardButton("partners", callback_data="source_partners")],
        [InlineKeyboardButton("skak_and_partners", callback_data="source_skak_and_partners")],
    ]
    return InlineKeyboardMarkup(keyboard)


def confirm_keyboard() -> InlineKeyboardMarkup:
    keyboard = [
        [
            InlineKeyboardButton("✅ Подтвердить", callback_data="confirm"),
            InlineKeyboardButton("❌ Отмена", callback_data="cancel"),
        ]
    ]
    return InlineKeyboardMarkup(keyboard)
