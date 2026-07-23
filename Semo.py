import asyncio
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# Configure logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# --- Configuration ---
TELEGRAM_BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"
TELEGRAM_CHANNEL_ID = "@S7S_TRADING"  # or numeric ID like -1001234567890


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handles the /start command."""
    await update.message.reply_text(
        "⚡ **Gold Alert Pro Bot Active**\n\n"
        "Commands:\n"
        "/status - Check bot connectivity\n"
        "/signal - Send a manual test signal to channel"
    )


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Check bot health status."""
    await update.message.reply_text("✅ Gold Alert Pro is online and monitoring XAU/USD.")


async def send_gold_alert(context: ContextTypes.DEFAULT_TYPE, alert_type: str, details: dict) -> None:
    """Formats and broadcasts market alerts (ICT / Market Structure) to your channel."""
    message = (
        f"🚨 **GOLD ALERT PRO: {alert_type.upper()}** 🚨\n\n"
        f"📊 **Asset:** XAU/USD\n"
        f"🎯 **Price Level:** {details.get('price', 'N/A')}\n"
        f"💡 **Structure:** {details.get('structure', 'BOS / FVG Detected')}\n"
        f"📈 **Direction:** {details.get('direction', 'BUY/SELL')}\n"
        f"🛑 **Stop Loss:** {details.get('sl', 'N/A')}\n"
        f"🎯 **Take Profit:** {details.get('tp', 'N/A')}\n\n"
        f"⚠️ *Manage risk carefully. Not financial advice.*"
    )
    
    await context.bot.send_message(
        chat_id=TELEGRAM_CHANNEL_ID,
        text=message,
        parse_mode="Markdown"
    )


async def manual_signal(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Trigger a sample signal for testing."""
    test_details = {
        "price": "2420.50",
        "structure": "Fair Value Gap (FVG) Retest + Bullish BOS",
        "direction": "BUY 🟢",
        "sl": "2412.00",
        "tp": "2438.00"
    }
    await send_gold_alert(context, "Bullish Setup", test_details)
    await update.message.reply_text("Broadcasted test signal to the channel!")


def main() -> None:
    """Starts the bot."""
    app = Application.builder().token(8770598056:AAEHhj-7bHa4cezkbyPt0rQw-RBZSus0CoQ).build()

    # Handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(CommandHandler("signal", manual_signal))

    print("🚀 Starting Gold Alert Pro...")
    app.run_polling()


if __name__ == "__main__":
    main()
