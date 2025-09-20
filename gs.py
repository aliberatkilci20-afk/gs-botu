from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler
import random
# Galatasaray haberleri/mesajları listesi
haberler = [
    "Galatasaray Süper Lig’de liderliğini sürdürüyor! 🦁",
    "Aslanlar Şampiyonlar Ligi’ne hazırlanıyor! 🔥",
    "Galatasaray, yeni transferini açıkladı! ⚽",
    "Florya’da antrenman coşkusu! 💛❤",
    "Cim Bom taraftarından büyük destek!"
]
taraftar_mesajlari = [
    "En büyük Cimbom! 💛❤",
    "Galatasaray aşkı bir başkadır! 🦁",
    "Aslanlar sahada, biz tribünde! 🔥"
]
# /start komutu
async def start(update: Update, context):
    await update.message.reply_text("Hoş geldin! 🦁 Galatasaray botuna bağlandın. Komutlar için /yardim yazabilirsin.")
# /yardim komutu
async def yardim(update: Update, context):
    text = (
        "/start - Botu başlat\n"
        "/haber - Rastgele Galatasaray haberi\n"
        "/taraftar - Taraftar mesajı\n"
        "/sampiyon - Cim Bom Bom!"
    )
    await update.message.reply_text(text)
# /haber komutu
async def haber(update: Update, context):
    await update.message.reply_text(random.choice(haberler))
# /taraftar komutu
async def taraftar(update: Update, context):
    await update.message.reply_text(random.choice(taraftar_mesajlari))
# /sampiyon komutu
async def sampiyon(update: Update, context):
    await update.message.reply_text("ŞAMPİYON GALATASARAY! 💛❤🦁")
# Botu başlatma
TOKEN = "7564901945:AAE10LAcUBQNVeX0Qvr6C37mNlLqenqLccw"  # kendi bot tokenini buraya yapıştır
app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("yardim", yardim))
app.add_handler(CommandHandler("haber", haber))
app.add_handler(CommandHandler("taraftar", taraftar))
app.add_handler(CommandHandler("sampiyon", sampiyon))
print("Bot çalışıyor... 🦁")
app.run_polling()
