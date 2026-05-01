import os
from functools import wraps

from telegram import Update
from telegram.ext import ContextTypes


def _get_allowed_ids() -> set[int]:
    raw = os.getenv("ALLOWED_TELEGRAM_IDS", "")
    return {int(id_.strip()) for id_ in raw.split(",") if id_.strip()}


def whitelist_only(func):
    @wraps(func)
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE, *args, **kwargs):
        user = update.effective_user
        if user is None or user.id not in _get_allowed_ids():
            return
        return await func(update, context, *args, **kwargs)
    return wrapper
