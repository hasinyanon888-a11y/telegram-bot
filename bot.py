from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters

TOKEN = "8620839604:AAFuZSAOgfXJSKrRiNz5BXQuE4GMM9GEExc"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [["خدمات ما", "تماس با ما"]]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    await update.message.reply_text("سلام! به ربات خوش آمدید 👋", reply_markup=reply_markup)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if text == "خدمات ما":
        await update.message.reply_text("لیست خدمات ما اینجاست...")
    elif text == "تماس با ما":
        await update.message.reply_text("راه‌های تماس با ما...")
    else:
        await update.message.reply_text("لطفاً از دکمه‌ها استفاده کنید.")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
app.run_polling()