# Telegram AI Bot (Python, python-telegram-bot, Gemini API)

This project is a Telegram bot that allows users to chat with an AI model powered by Google Gemini.
It supports normal text chat, AI responses, and logging of media such as photos, documents, stickers, videos, and voice messages.

---

## Features

* Responds to `/start` and `/hello` commands
* Handles text messages using an AI model
* Logs user media (photos, documents, stickers, voice, videos)
* Displays typing indicator before sending AI response
* Uses `google-generativeai` Gemini 2.5 Flash model
* Environment variables loaded via `.env`

---

## Project Structure

```
root/
├── bot.py
├── ai.py
├── .env
├── requirements.txt
└── README.md
```

---

## Requirements

Install dependencies:

```
pip install python-telegram-bot==20.7 python-dotenv google-generativeai
```

---

## Environment Variables

Create a `.env` file in the project root:

```
BOT_TOKEN=YOUR_TELEGRAM_BOT_TOKEN
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

---

## How It Works

### 1. Telegram Bot Logic (`bot.py`)

* Registers command handlers (`/start`, `/hello`)
* For text messages → passes content to AI
* For non-text messages → logs message details
* Runs bot using polling

### 2. AI Model (`ai.py`)

Uses Gemini 2.5 Flash with a system prompt:

* Explains topics like a science educator
* Gives simple, beginner-friendly explanations
* Responds only in plain text

---

## Running the Bot

Run the bot with:

```
python bot.py
```

If the environment variables are correct, you will see:

```
Bot is starting...
```

Your bot is now live.

---

## Example Interaction

**User:** Hello
**Bot:** Hello John

**User:** Explain gravity
**Bot:** Gravity is the force that pulls objects toward each other...

---
