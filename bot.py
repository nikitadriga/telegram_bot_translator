import logging
import os

from dotenv import load_dotenv
import deepl
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
DEEPL_API_KEY = os.getenv("DEEPL_API_KEY")

if not TELEGRAM_BOT_TOKEN:
    raise ValueError("TELEGRAM_BOT_TOKEN не найден.")

if not DEEPL_API_KEY:
    raise ValueError("DEEPL_API_KEY не найден.")

translator = deepl.Translator(DEEPL_API_KEY)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Привет! Я автоматически перевожу между русским и немецким.\n\n"
        "Как я работаю:\n"
        "- Русский -> Немецкий\n"
        "- Немецкий -> Русский\n\n"
        "Просто отправь мне текст."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Просто отправь мне текст на русском или немецком. "
        "Я сам определю язык и переведу в другую сторону."
    )


async def translate_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message or not update.message.text:
        return

    user_text = update.message.text.strip()

    if not user_text:
        await update.message.reply_text("Пожалуйста, отправь текст для перевода.")
        return

    try:
        # Сначала переводим на немецкий, чтобы DeepL определил язык
        result_de = translator.translate_text(user_text, target_lang="DE")
        detected_lang = result_de.detected_source_lang

        if detected_lang == "RU":
            await update.message.reply_text(
                f"🇩🇪 Перевод:\n\n{result_de.text}"
            )
            return

        if detected_lang == "DE":
            result_ru = translator.translate_text(user_text, target_lang="RU")
            await update.message.reply_text(
                f"🇷🇺 Перевод:\n\n{result_ru.text}"
            )
            return

        await update.message.reply_text(
            f"Я определил язык как {detected_lang}.\n"
            "Сейчас я поддерживаю только русский и немецкий."
        )

    except Exception as e:
        logger.exception("Ошибка при переводе")
        await update.message.reply_text(f"Ошибка: {e}")


def main() -> None:
    app = Application.builder().token(TELEGRAM_BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, translate_message))

    print("Бот запущен...")
    app.run_polling()


if __name__ == "__main__":
    main()