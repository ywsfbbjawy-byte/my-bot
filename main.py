import telebot
import yt_dlp
import os

# التوكن الخاص بك
API_TOKEN = '5768603859:AAEpfTTb1UdGtY4obb0bh1aNaKqppa-PYGM'
bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    url = message.text
    if "tiktok.com" in url:
        bot.reply_to(message, "⏳ جاري محاولة تحميل الفيديو... انتظر ثواني")
        try:
            ydl_opts = {
                'outtmpl': 'video.%(ext)s',
                'format': 'best',
                'quiet': True,
            }
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            
            # إرسال الفيديو المحمل
            for file in os.listdir():
                if file.startswith("video"):
                    with open(file, 'rb') as f:
                        bot.send_video(message.chat.id, f)
                    os.remove(file)
                    break
        except Exception:
            bot.reply_to(message, "❌ عذراً، تيك توك يمنع تحميل هذا الرابط (خاصة الصور). جرب فيديو عادي.")
    else:
        bot.reply_to(message, "أرسل رابط تيك توك.")

bot.polling(none_stop=True)
