import telebot
import requests
from urllib.parse import quote
from deep_translator import GoogleTranslator

# =========================
# TELEGRAM BOT TOKEN
# =========================

TOKEN = "8834617707:AAEjfEXVGVbZeGv279Wdhw_XLJuKMNQw4Ks"

bot = telebot.TeleBot(TOKEN)

# =========================
# START COMMAND
# =========================

@bot.message_handler(commands=['start'])
def start(message):

    bot.reply_to(
        message,
        "👋 Welcome!\n\nHindi ya English me prompt bhejo aur AI image generate hogi 🎨"
    )

# =========================
# IMAGE GENERATOR
# =========================

@bot.message_handler(func=lambda message: True)
def generate_image(message):

    try:

        user_prompt = message.text

        waiting = bot.reply_to(
            message,
            "⏳ Image generate ho rahi hai..."
        )

        # Hindi to English Translate
        translated_prompt = GoogleTranslator(
            source='auto',
            target='en'
        ).translate(user_prompt)

        # Encode Prompt
        encoded_prompt = quote(translated_prompt)

        # Free AI Image URL
        image_url = f"https://image.pollinations.ai/prompt/{encoded_prompt}"

        # Download Image
        response = requests.get(image_url)

        # Save Image
        with open("generated.jpg", "wb") as f:
            f.write(response.content)

        # Send Image
        with open("generated.jpg", "rb") as photo:

            bot.send_photo(
                message.chat.id,
                photo,
                caption=f"🎨 Prompt:\n{user_prompt}"
            )

        # Delete Waiting Message
        bot.delete_message(
            message.chat.id,
            waiting.message_id
        )

    except Exception as e:

        bot.reply_to(
            message,
            f"❌ Error:\n{e}"
        )

# =========================
# RUN BOT
# =========================

print("✅ Bot Running Successfully...")

bot.infinity_polling(skip_pending=True)