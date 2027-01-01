import os
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo

# የእርስዎ ቴሌግራም Bot Token እና የቢንጎ ዌብ አፕ ሊንክ
BOT_TOKEN = "8838294827:AAFueHWFy4w0Jlc8KRmgvJ09DrEPWZN19uU"
WEB_APP_URL = "https://melese16.github.io/adis-bingo/"

# ለአቀባበል የሚላክ ፎቶ
WELCOME_PHOTO = "https://unsplash.com"

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    user_name = message.from_user.first_name or "ተጫዋች"
    
    markup = InlineKeyboardMarkup()
    play_btn = InlineKeyboardButton(
        text="🎱 ቢንጎ ተጫወት (Play Bingo)",
        web_app=WebAppInfo(url=WEB_APP_URL)
    )
    markup.add(play_btn)
    
    caption_text = (
        f"🎉 እንኳን ወደ **Addis Bingo** በደህና መጡ {user_name}!\n\n"
        "🎱 ባለ 75 ቁጥር ቢንጎ እና 🎡 የስፒን ጨዋታ\n"
        "💳 ፈጣን የቴሌብር ገቢ እና ወጪ\n"
        "🎁 ጓደኛ ሲጋብዙ 5 ብር ቦነስ!\n\n"
        "ጨዋታውን ለመጀመር ከታች ያለውን ቁልፍ ይጫኑ 👇"
    )
    
    bot.send_photo(
        chat_id=message.chat.id,
        photo=WELCOME_PHOTO,
        caption=caption_text,
        parse_mode="Markdown",
        reply_markup=markup
    )

# Render ነፃ ሰርቨር እንዳይዘጋው የሚያደርግ ክፍል
class KeepAliveHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Addis Bingo Bot is Running!")

def run_web_server():
    port = int(os.environ.get("PORT", 8080))
    server = HTTPServer(("0.0.0.0", port), KeepAliveHandler)
    server.serve_forever()

threading.Thread(target=run_web_server, daemon=True).start()

print("Addis Bingo ቦት ስራ ጀምሯል...")
bot.infinity_polling()
