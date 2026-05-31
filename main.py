import telebot

TOKEN = "8875639806:AAHHkjgzUQ4YTZrCzHh3HYkAUdZ98ffM8HI"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "دولت NGCoin فعال شد ✅")

print("Bot Started...")

bot.infinity_polling()