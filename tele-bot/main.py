from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    filters,
)

from config import API_KEY
from handlers.start import start
from handlers.text import handle_text
from handlers.buttons import button
from services import json_loader
from parser import parser

data = json_loader.load_buildings_from_file("result.json")

def main():
    app = Application.builder().token(API_KEY).build()
    app.bot_data["index"] = data

    try:
        parser()
    except Exception as e:
        print(f"Parser error: {e}")
        return
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    app.add_handler(CallbackQueryHandler(button))

    app.run_polling()

if __name__ == "__main__":
    main()