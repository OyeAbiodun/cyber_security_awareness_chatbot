from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, filters
from app.config import config
from app.handlers.start_handler import start_handler
from app.handlers.help_handler import help_handler
from app.handlers.quiz_handler import quiz_handler, quiz_callback_handler
from app.handlers.progress_handler import progress_handler
from app.handlers.message_handler import message_handler
import logging

logger = logging.getLogger(__name__)

def setup_bot() -> Application:
    """Initialize and configure the Telegram bot"""
    
    # Create application
    application = Application.builder().token(config.TELEGRAM_BOT_TOKEN).build()
    
    # Add command handlers
    application.add_handler(CommandHandler("start", start_handler))
    application.add_handler(CommandHandler("help", help_handler))
    application.add_handler(CommandHandler("quiz", quiz_handler))
    application.add_handler(CommandHandler("progress", progress_handler))
    
    # Add callback query handler for quiz buttons
    application.add_handler(CallbackQueryHandler(quiz_callback_handler))
    
    # Add message handler for text messages
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message_handler))
    
    logger.info("Bot handlers configured successfully")
    
    return application

def run_bot():
    """Run the bot"""
    from telegram import Update
    
    logger.info("Starting CyberWise Telegram Bot...")
    
    application = setup_bot()
    
    # Start polling
    application.run_polling(allowed_updates=Update.ALL_TYPES)
    
    logger.info("Bot stopped")

if __name__ == '__main__':
    from telegram import Update
    run_bot()
