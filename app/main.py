from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters
from app.core.settings import BaseSettings
from app.bot.handlers.start import start_handler
from app.bot.handlers.menu import handle_menu
from app.bot.handlers.ticket import handle_ticket
from app.bot.states import WAITING_FOR_ISSUE, MAIN_MENU
from app.core.settings import settings

token = settings.BOT_TOKEN


def run_bot():
    PROXY = "socks5://127.0.0.1:10808"
    app = (
        ApplicationBuilder()
        .token(BOT_TOKEN)
        .proxy(PROXY)
        .get_updates_proxy(PROXY)
        .build()
    )

    # start
    app.add_handler(start_handler)

    # menu handler
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_menu))

    # ticket handler (priority logic later we refine)
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_ticket))

    print("Bot is running...")
    app.run_polling()