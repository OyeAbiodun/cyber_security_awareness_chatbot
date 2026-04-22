from telegram import Update
from telegram.ext import ContextTypes
from app.database.db import get_db
from app.services.progress_service import progress_service
import logging

logger = logging.getLogger(__name__)

async def start_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /start command"""
    telegram_id = update.effective_user.id
    username = update.effective_user.username
    first_name = update.effective_user.first_name
    
    # Get or create user
    db = get_db()
    try:
        user = progress_service.get_or_create_user(db, telegram_id, username, first_name)
    finally:
        db.close()
    
    welcome_text = f"""🛡️ *Welcome to CyberWise!*

Hello {first_name}! I'm your cybersecurity awareness companion.

*What I Can Help You With:*
🎣 Phishing Awareness
🔐 Password Security
📥 Safe Downloads
🎭 Social Engineering Defense

*Commands:*
/quiz - Take a cybersecurity quiz
/progress - Check your learning progress
/help - Show all commands

*Or just chat with me!* Ask questions like:
• "Tell me about phishing"
• "How do I create strong passwords?"
• "What is social engineering?"

Let's boost your security awareness! 🚀"""
    
    await update.message.reply_text(welcome_text, parse_mode='Markdown')
    logger.info(f"Start command from user {telegram_id}")
