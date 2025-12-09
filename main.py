from telegram import Update
from telegram.ext import Application,CommandHandler,CallbackQueryHandler,ContextTypes,ConversationHandler,MessageHandler,filters
from handler.handlers import start,handle_massege,callbeck_handler

TOKEN = "8375949175:AAFYrOEQvM-eTsdiAitaFTG2TLRKfAA2lFA"

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start",start))
    app.add_handler(MessageHandler(filters.TEXT,handle_massege))
    app.add_handler(CallbackQueryHandler(callbeck_handler))
    print("bot ishga tushdi...")
    app.run_polling()

if __name__ == "__main__":
    main()
