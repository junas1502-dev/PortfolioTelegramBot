import telebot
import os

TOKEN = os.getenv('TELEGRAM_TOKEN')
bot = telebot.TeleBot(TOKEN)

data = {"cash": 1247, "acciones": 15, "roi": 3.2}

@bot.message_handler(commands=['portfolio'])
def portfolio(m):
    bot.reply_to(m, f"""📈 **Portfolio**
💰 Cash: ${data['cash']:,} COP
📊 Acciones: {data['acciones']}
🎯 ROI: +{data['roi']}%""")

@bot.message_handler(commands=['dca'])
def dca(m):
    bot.reply_to(m, "🛒 DCA: 2 acciones $14,000")

print("PortfolioBot LIVE")
bot.polling()
