from telegram import ReplyKeyboardMarkup, KeyboardButton

def main_menu_keyboard():
    return ReplyKeyboardMarkup(
        [
            [KeyboardButton("Buildings")],
            [KeyboardButton("Count")],
        ],
        resize_keyboard=True,
    )