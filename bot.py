import os
import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters

TELEGRAM_TOKEN = os.getenv("8726636753:AAFfuaESrWAiG3BsoFwhXNe64g3hFoSluag")
WEATHER_API_KEY = os.getenv("69b6b1614ced625087f65adf2dbaf4d0")

async def get_weather(update: Update, context: ContextTypes.DEFAULT_TYPE):
    city = update.message.text

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric&lang=it"
    response = requests.get(url)
    data = response.json()

    if data.get("cod") != 200:
        await update.message.reply_text("❌ Città non trovata.")
        return

    temperature = data["main"]["temp"]
    description = data["weather"][0]["description"]

    message = (
        f"🌍 Meteo a {city}:\n"
        f"🌡 Temperatura: {temperature}°C\n"
        f"☁️ Condizioni: {description}"
    )

    await update.message.reply_text(message)

app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, get_weather))

print("Bot avviato...")
app.run_polling()
