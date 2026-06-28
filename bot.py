from telebot import TeleBot
import os
from datetime import datetime

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    print("❌ BOT_TOKEN پیدا نشد!")
    exit(1)

bot = TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "سلام! ربات تست فعاله 🚀")

@bot.message_handler(commands=['time'])
def time_command(message):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    bot.reply_to(message, f"زمان: {now}")

@bot.message_handler(commands=['ping'])
def ping(message):
    bot.reply_to(message, "✅ زنده‌ام!")

@bot.message_handler(func=lambda m: True)
def echo(message):
    bot.reply_to(message, message.text)

if __name__ == "__main__":
    print("ربات شروع شد...")
    bot.infinity_polling()
