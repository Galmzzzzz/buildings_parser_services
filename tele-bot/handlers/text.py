from telegram import Update
from telegram.ext import ContextTypes
from keyboards.inline import buildings_keyboard
from models import buildingDict

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    index: buildingDict.BuildingsDict = context.application.bot_data.get("index")
    if not index:
        await update.message.reply_text("Ошибка инициализации данных.")
        return

    if text == "Buildings":
        n = context.chat_data.get("building_index", 0)

        buildings_list = index.get_buildings(n, 5)
        if not buildings_list:
            await update.message.reply_text("Больше зданий нет!")
            return

        await update.message.reply_text(
            "Выберите здание:",
            reply_markup=buildings_keyboard(buildings_list),
        )
        return

    elif text == "Count":
        await update.message.reply_text(f"Всего зданий: {index.count()}")
        return