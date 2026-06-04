from telegram import InlineKeyboardButton, InlineKeyboardMarkup

def buildings_keyboard(buildings):
    keyboard = []

    for building in buildings:
        keyboard.append([
            InlineKeyboardButton(
                text=building.name,
                callback_data=f"building:{building.name}",
            )
        ])

    keyboard.append([
        InlineKeyboardButton("⬅ Back", callback_data="prev"),
        InlineKeyboardButton("Next ➡", callback_data="next"),
    ])

    return InlineKeyboardMarkup(keyboard)