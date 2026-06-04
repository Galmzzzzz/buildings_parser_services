from telegram import Update
from telegram.ext import ContextTypes
from keyboards.reply import main_menu_keyboard

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "choose",
        reply_markup=main_menu_keyboard(),
    )