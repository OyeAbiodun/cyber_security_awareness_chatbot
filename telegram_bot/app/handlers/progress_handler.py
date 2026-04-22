from telegram import Update
from telegram.ext import ContextTypes
from app.database.db import get_db
from app.services.progress_service import progress_service
import logging

logger = logging.getLogger(__name__)

async def progress_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /progress command"""
    telegram_id = update.effective_user.id
    
    db = get_db()
    try:
        # Get or create user
        user = progress_service.get_or_create_user(
            db, 
            telegram_id,
            update.effective_user.username,
            update.effective_user.first_name
        )
        
        # Get statistics
        stats = progress_service.get_user_stats(db, user.id)
        quiz_history = progress_service.get_quiz_history(db, user.id)
        
        # Format message
        message = progress_service.format_progress_message(stats, quiz_history)
        
        await update.message.reply_text(message, parse_mode='Markdown')
        logger.info(f"Progress command from user {telegram_id}")
        
    except Exception as e:
        logger.error(f"Error in progress handler: {e}")
        await update.message.reply_text(
            "Sorry, there was an error retrieving your progress. Please try again."
        )
    finally:
        db.close()
