# Telegram Translator Bot

A Telegram bot that translates text between German 🇩🇪 and Russian 🇷🇺 using the DeepL API.

## Features

* Translate DE → RU and RU → DE
* Simple and fast interaction via Telegram
* Uses DeepL API for high-quality translations

## Tech Stack

* Python
* aiogram
* DeepL API
* dotenv

## Installation

1. Clone the repository:

```
git clone https://github.com/your-username/telegram-translator-bot.git
cd telegram-translator-bot
```

2. Create virtual environment:

```
python -m venv .venv
```

3. Activate it (Windows):

```
.venv\Scripts\activate
```

4. Install dependencies:

```
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the root folder:

```
TELEGRAM_TOKEN=your_telegram_bot_token
DEEPL_API_KEY=your_deepl_api_key
```

## Run the bot

```
python bot.py
```

## Author

Mykyta Driha