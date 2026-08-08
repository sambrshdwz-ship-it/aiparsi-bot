import telebot
import requests

# اطلاعات خود را اینجا وارد کنید
TELEGRAM_TOKEN = "توکن_ربات_تلگرام_شما"
GEMINI_API_KEY = "کلید_api_جمنای_شما"

bot = telebot.TeleBot(TELEGRAM_TOKEN)

def ask_gemini(prompt_text):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={GEMINI_API_KEY}"
    headers = {'Content-Type': 'application/json'}
    data = {
        "contents": [{
            "parts": [{"text": prompt_text}]
        }]
    }
    try:
        response = requests.post(url, json=data, headers=headers)
        result = response.json()
        ai_reply = result['candidates'][0]['content']['parts'][0]['text']
        return ai_reply
    except Exception as e:
        return "متأسفانه در پردازش درخواست شما خطایی رخ داد."

# دستور استارت با پیام درود فراوان
@bot.message_handler(commands=['start'])
def send_welcome(message):
    welcome_text = (
        "درود فراوان! 🌿\n\n"
        "به ربات هوش مصنوعی «هوش پارسی» خوش آمدید.\n"
        "من اینجا هستم تا در پاسخ به پرسش‌ها، ایده‌پردازی‌ها و گفتگوهای متنی‌تان همراه شما باشم. هر موضوعی که دوست دارید را بفرستید تا با هم درباره‌اش گفتگو کنیم!"
    )
    bot.reply_to(message, welcome_text, parse_mode="Markdown")

# پاسخ به پیام‌های متنی و ارسال به جمنای
@bot.message_handler(func=lambda message: True)
def handle_all_messages(message):
    user_text = message.text
    bot.send_chat_action(message.chat.id, 'typing')
    ai_response = ask_gemini(user_text)
    bot.reply_to(message, ai_response)

if name == "main":
    print("ربات روشن شد...")
    bot.infinity_polling()