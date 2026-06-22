from telegram import Update
from telegram.ext import CommandHandler, ContextTypes
from app.bot.keyboards.main_menu import main_menu_keyboard
from app.bot.states import MAIN_MENU


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["state"] = MAIN_MENU

    await update.message.reply_text(
        "Welcome to the support system \n Select one of the options",
        reply_markup=main_menu_keyboard
    )


start_handler = CommandHandler("start", start)