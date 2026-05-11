from telegram import Update
from telegram.ext import ContextTypes
from app.database.db import get_db
from app.services.progress_service import progress_service
from app.services.quiz_service import quiz_service
import logging

logger = logging.getLogger(__name__)


def _build_topics_block() -> str:
    """Build the list of available topics from quiz_service, so it stays
    in sync as new topics are added."""
    lines = []
    for topic in quiz_service.get_all_topics():
        info = quiz_service.get_topic_info(topic)
        # strip the trailing " Quiz" so the welcome reads like a topic name
        title = info.get("title", topic.replace("_", " ").title())
        if title.endswith(" Quiz"):
            title = title[:-5]
        lines.append(f"- {title}")
    return "\n".join(lines)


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

    topics_block = _build_topics_block()
    total_topics = len(quiz_service.get_all_topics())

    welcome_text = f"""*Welcome to CyberWise*

Hello {first_name}. I'm your cybersecurity awareness assistant.

*Topics I can help you with ({total_topics}):*
{topics_block}

*Commands:*
/quiz - Take a cybersecurity quiz
/progress - Check your learning progress
/help - Show all commands

*Or just ask a question, for example:*
- "Tell me about phishing"
- "How do I create a strong password?"
- "What is data privacy?"
- "How do I secure my phone?"

Let's get started."""

    await update.message.reply_text(welcome_text, parse_mode='Markdown')
    logger.info(f"Start command from user {telegram_id}")
