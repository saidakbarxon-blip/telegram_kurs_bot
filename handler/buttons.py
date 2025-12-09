from telegram import Update,ReplyKeyboardMarkup,KeyboardButton,InlineKeyboardButton,InlineKeyboardMarkup
from telegram.ext import CommandHandler,ContextTypes

def main():
    button = [
        [KeyboardButton("python")],
        [KeyboardButton("django"),
         KeyboardButton("sql")
        ],
        [KeyboardButton("frontend")]
    ]

    return ReplyKeyboardMarkup(button,resize_keyboard=True)

def cours_menu(key):
    button = [
        [InlineKeyboardButton("Description",callback_data=f"desc:{key}")],
        [InlineKeyboardButton("Materials",callback_data=f"mat:{key}")],
        [InlineKeyboardButton("Ortga",callback_data="back")]
    ]
    return InlineKeyboardMarkup(button)

    