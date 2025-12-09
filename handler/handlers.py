from telegram import Update,InlineKeyboardButton,InlineKeyboardMarkup
from telegram.ext import Application,CommandHandler,CallbackQueryHandler,ContextTypes
from handler.buttons import main,cours_menu
from handler.courses import COURSES

async def start(update:Update,context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Salom",reply_markup=main())

def detect_course(text,mapping):
    text = text.lower()

    if text in mapping:
        return mapping[text]
    
    for key in mapping():
        if key in text:
            return mapping[key]
        return None

async def handle_massege(update:Update,context:ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()

    mapping = {
        "python":"python",
        "django":"django",
        "sql":"sql",
        "frontend":"frontend"
    }

    if text in mapping:
        key = mapping[text]
        course = COURSES[key]

        await update.message.reply_text(f"{course["title"]}\nKurs bo'yicha nimani bilishni xoxlaysiz?", reply_markup=cours_menu(key))

    else:
        await update.message.reply_text("Iltimos menudagi tugmalardan foydalaning")

async def callbeck_handler(update:Update,context:ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    data =  query.data

    await query.answer()

    if data == "back":
        await query.edit_message_text("Quydagi kurslardan birini tanlang")

        await query.message.reply_text("Menyuga qaytdingiz", reply_markup=main())

    action, key = data.split(":")
    cours = COURSES[key]

    if action == "desc":
        text = f"{cours["title"]}\n{cours["description"]}" 
        await query.edit_message_text(text)

    elif action == "mat":
        lince = [f"{cours["title"]} materiallar:\n"]
        for name, url in cours["materials"]:
            lince.append(f"- [{name} {url}]")

        await query.edit_message_text("\n".join(lince))

