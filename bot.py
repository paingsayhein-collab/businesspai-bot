
import logging
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters
from openai import OpenAI

# Configuration
TELEGRAM_BOT_TOKEN = '7841404369:AAGVEyNFhRF5_rLV-DRCYd7vo0KpLlkglEM'
OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY')
OPENAI_MODEL = 'gpt-4.1-mini'

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Initialize OpenAI client
openai_client = OpenAI(api_key=OPENAI_API_KEY)

async def start(update: Update, context) -> None:
    """Sends a welcome message when the command /start is issued."""
    welcome_message_mm = """မင်္ဂလာပါ! BusinessPai မှ ကြိုဆိုပါတယ်။
ကျွန်ုပ်သည် သင့်လုပ်ငန်းဆိုင်ရာ မေးခွန်းများ၊ အကြံဉာဏ်များနှင့် လုပ်ငန်းတာဝန်များကို ကူညီပေးနိုင်သော AI လက်ထောက်တစ်ဦး ဖြစ်ပါသည်။
မည်သို့ ကူညီပေးရမည်ကို ပြောပြပေးပါ။
"""
    await update.message.reply_text(welcome_message_mm)

async def help_command(update: Update, context) -> None:
    """Sends a help message when the command /help is issued."""
    help_message_en = """Hello! I'm BusinessPai, your business-focused AI assistant.
I can help you with:
- Business questions and advice
- Market insights
- Strategy formulation
- And much more!

Just ask me anything related to your business.
"""
    help_message_mm = """မင်္ဂလာပါ! ကျွန်ုပ်သည် BusinessPai ဖြစ်ပါသည်။ လုပ်ငန်းဆိုင်ရာ AI လက်ထောက်တစ်ဦး ဖြစ်ပါသည်။
ကျွန်ုပ်သည် သင့်အား အောက်ပါတို့ဖြင့် ကူညီပေးနိုင်ပါသည်။
- လုပ်ငန်းဆိုင်ရာ မေးခွန်းများနှင့် အကြံဉာဏ်များ
- စျေးကွက်ဆိုင်ရာ အချက်အလက်များ
- မဟာဗျူဟာများ ချမှတ်ခြင်း
- အခြားများစွာသော အရာများ

သင်၏ လုပ်ငန်းနှင့် ပတ်သက်၍ မည်သည့်အရာကိုမဆို မေးမြန်းနိုင်ပါသည်။
"""
    await update.message.reply_text(help_message_en + "\n\n" + help_message_mm)

async def handle_message(update: Update, context) -> None:
    """Handles incoming messages and uses OpenAI to generate responses."""
    user_message = update.message.text
    logger.info(f"User message: {user_message}")

    try:
        response = openai_client.chat.completions.create(
            model=OPENAI_MODEL,
            messages=[
                {"role": "system", "content": "You are BusinessPai, a professional and helpful business-focused AI assistant. You provide business advice, answer business questions, and assist with business tasks. Support both Myanmar (Burmese) and English languages. Be concise and professional."},
                {"role": "user", "content": user_message}
            ],
            max_tokens=500,
            temperature=0.7,
        )
        bot_response = response.choices[0].message.content
        await update.message.reply_text(bot_response)
    except Exception as e:
        logger.error(f"Error communicating with OpenAI: {e}")
        await update.message.reply_text("I apologize, but I'm currently unable to process your request. Please try again later.")

def main() -> None:
    """Start the bot."""
    application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()

    # Register handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    # Run the bot until the user presses Ctrl-C
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()
