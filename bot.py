import os
import telebot
from google import genai

# خواندن توکن و کلید API از متغیرهای محیطی Railway
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# بررسی صحت وجود توکن
if not TELEGRAM_TOKEN:
  raise ValueError("TELEGRAM_TOKEN environment variable is missing!")

bot = telebot.TeleBot(TELEGRAM_TOKEN)

# تنظیمات هوش مصنوعی جمنای
client = genai.Client(api_key=GEMINI_API_KEY)


# دستور شروع ربات
@bot.message_handler(commands=['start'])
def send_welcome(message):
  bot.reply_to(
      message,
      'درود فراوان! 🌱\n\nبه ربات هوش مصنوعی «هوش پارسی» خوش آمدید.\nمن اینجا'
      ' هستم تا در پاسخ به پرسش‌ها، ایده‌پردازی‌ها و گفتگوهای متنی‌تان همراه'
      ' شما باشم. هر موضوعی که دوست دارید را بفرستید تا با هم درباره‌اش'
      ' گفتگو کنیم!',
  )


# پاسخ به پیام‌های متنی کاربران با استفاده از جمنای
@bot.message_handler(func=lambda message: True)
def handle_message(message):
  try:
    # ارسال پیام کاربر به مدل جمنای (مدل پیش‌فرض و سریع)
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=message.text,
    )
    bot.reply_to(message, response.text)
  except Exception as e:
    bot.reply_to(message, 'متأسفانه در پردازش درخواست شما خطایی رخ داد.')


# روشن نگه داشتن و اجرای مداوم ربات
print('Bot is running...')
bot.infinity_polling()
