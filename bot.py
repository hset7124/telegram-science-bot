from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters
from dotenv import load_dotenv
import os
import textwrap
from ai import ask_ai

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

# -----------------------------
# COMMAND HANDLERS
# -----------------------------
async def hello(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(f'Hello {update.effective_user.first_name}')

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Welcome! You can now chat directly.\n"
        "Send me any text message, and I'll respond using AI!\n"
        )

# -----------------------------
# MESSAGE LOGGER (PHOTOS, DOCS, ETC.)
# -----------------------------
async def handleMessage(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user

    response = textwrap.dedent(f"""
    ------ User Details ------
    From: {user.first_name} {user.last_name or ''}
    Username: @{user.username or 'N/A'}
    User ID: {user.id}
    """).strip() + "\n"

    msg = update.effective_message

    if msg.photo:
        response += "Message Type: PHOTO\n"
    elif msg.document:
        response += f"Message Type: DOCUMENT ({msg.document.file_name})\n"
    elif msg.sticker:
        response += f"Message Type: STICKER ({msg.sticker.emoji})\n"
    elif msg.voice:
        response += "Message Type: VOICE\n"
    elif msg.video:
        response += "Message Type: VIDEO\n"
    else:
        response += "Message Type: UNKNOWN\n"

    print(response)
    print("----- End of Message -----\n")

    await update.message.reply_text("Received your media!")

# -----------------------------
# AI MESSAGE PROCESSOR
# -----------------------------
async def process_user_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    message = update.effective_message

    if not message.text:
        await message.reply_text("Please send a text message for AI processing.")
        return

    user_prompt = message.text

    # Show typing indicator
    await context.bot.send_chat_action(chat_id=message.chat_id, action="typing")

    # Call your AI function
    ai_response = ask_ai(user_prompt)

    # Send response
    await message.reply_text(ai_response)

# -----------------------------
# MAIN FUNCTION
# -----------------------------
def main():
    print("Bot is starting...")
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    # Commands
    app.add_handler(CommandHandler("hello", hello))
    app.add_handler(CommandHandler("start", start))

    # AI for all normal text messages (except commands)
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, process_user_message))

    # Handle all NON-TEXT messages (photos, docs, stickers, voice, etc.)
    app.add_handler(MessageHandler(~filters.TEXT & ~filters.COMMAND, handleMessage))

    app.run_polling()

if __name__ == '__main__':
    main()
