import secrets
from telegram import Update
from telegram.ext import ContextTypes
from app.bot.states import MAIN_MENU
from app.bot.keyboards.main_menu import main_menu_keyboard


async def handle_ticket(update: Update, context: ContextTypes.DEFAULT_TYPE):
    issue_text = update.message.text
    context.user_data["issue"] = issue_text
    ticket_id = secrets.randbelow(90000) + 10000

    await update.message.reply_text(
        f"Your ticket has been registered\n"
        f"tracking number {ticket_id}\n\n"
        "Our experts will contact you soon",
        reply_markup=main_menu_keyboard
    )

    context.user_data["state"] = MAIN_MENU

    return MAIN_MENU