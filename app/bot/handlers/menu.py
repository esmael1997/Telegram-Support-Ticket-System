from telegram import Update, ReplyKeyboardRemove
from telegram.ext import ContextTypes
from app.bot.states import WAITING_FOR_ISSUE, MAIN_MENU
from app.bot.keyboards.main_menu import main_menu_keyboard


async def handle_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    state = context.user_data.get("state")

    # CONTACT SUPPORT
    if text == "Contact us directly":
        await update.message.reply_text(
            "Support contact numbers:\n\n09130096684\n0212222222",
            reply_markup=main_menu_keyboard
        )
        return MAIN_MENU

    # CREATE TICKET
    if text == "Register the problem":
        context.user_data["state"] = WAITING_FOR_ISSUE

        await update.message.reply_text(
            "Please enter your problem",
            reply_markup=ReplyKeyboardRemove()
        )
        return WAITING_FOR_ISSUE

    await update.message.reply_text(
        "Please select one of the options",
        reply_markup=main_menu_keyboard
    )

    return MAIN_MENU