from telebot import TeleBot
import os
from datetime import datetime

TOKEN = os.getenv("BOT_TOKEN")

bot = TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, 
        "👋 سلام! من ربات تست کامل هستم.\n"
        "از دستورات زیر استفاده کن:\n"
        "/help - راهنما\n"
        "/time - زمان\n"
        "/ping - تست\n"
        "/info - اطلاعات")

@bot.message_handler(commands=['help'])
def help_command(message):
    bot.reply_to(message, 
        "📋 دستورات موجود:\n"
        "/start - شروع\n"
        "/help - این پیام\n"
        "/time - نمایش زمان\n"
        "/ping - چک کردن وضعیت\n"
        "/info - اطلاعات ربات")

@bot.message_handler(commands=['time'])
def time_command(message):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    bot.reply_to(message, f"🕒 زمان فعلی:\n{now}")

@bot.message_handler(commands=['ping'])
def ping(message):
    bot.reply_to(message, "✅ ربات کاملاً زنده و فعاله!")

@bot.message_handler(commands=['info'])
def info(message):
    bot.reply_to(message, 
        "🤖 اطلاعات ربات:\n"
        "• ساخته شده با Python + Telebot\n"
        "• میزبانی: GitHub Actions (رایگان)\n"
        "• همیشه آنلاین ۲۴ ساعته")

@bot.message_handler(func=lambda m: True)
def echo(message):
    text = message.text.lower()
    if "سلام" in text or "hi" in text:
        bot.reply_to(message, "سلام! چطوری؟ 😊")
    elif "خوب" in text or "خوبی" in text:
        bot.reply_to(message, "مرسی! تو خوبی؟")
    else:
        bot.reply_to(message, f"دریافت شد: {message.text}\n\nبرای دیدن دستورات /help بزن.")

if __name__ == "__main__":
    print("🚀 ربات کامل شروع شد...")
    bot.infinity_polling()
