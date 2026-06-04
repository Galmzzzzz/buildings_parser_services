from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from keyboards.inline import buildings_keyboard
from models import buildingDict

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    index: buildingDict.BuildingsDict = context.application.bot_data.get("index")
    if not index:
        await query.message.edit_text("Ошибка инициализации данных.")
        return

    n = context.chat_data.get("building_index", 0)

    if query.data == "next":
        n += 5

    elif query.data == "prev":
        n = max(0, n - 5)


    if query.data == "back":
        buildings_list = index.get_buildings(n, 5)
        await query.message.edit_text(
            "Выберите здание:",
            reply_markup=buildings_keyboard(buildings_list),
        )

    elif query.data and query.data.startswith("building:"):
        building_name = query.data.split("building:", 1)[1]
        building = index.find_by_name(building_name)

        if building:
            
            back_keyboard = InlineKeyboardMarkup([
                [InlineKeyboardButton("⬅ Назад к списку", callback_data="back_to_list")]
            ])
            await query.message.edit_text(
                building.format_message(),
                reply_markup=back_keyboard,
                parse_mode="HTML",
                disable_web_page_preview=True
                
            )
        else:
            await query.message.edit_text("Здание не найдено!")
        return

    context.chat_data["building_index"] = n
    buildings_list = index.get_buildings(n, 5)

    if not buildings_list:
        await query.message.edit_text("Больше зданий нет!")
        return



    await query.message.edit_text(
        "Выберите здание:",
        reply_markup=buildings_keyboard(buildings_list),
    )


