from telegram import Update
from telegram.ext import ContextTypes
from app.services.intent_service import intent_service
from app.services.content_service import content_service
from app.services.progress_service import progress_service
from app.services.llm_service import llm_service
from app.database.db import get_db
from app.database.models import ChatSession, Message
from datetime import datetime, timezone, timedelta
import logging

logger = logging.getLogger(__name__)


async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle regular text messages"""
    telegram_id = update.effective_user.id
    username = update.effective_user.username
    first_name = update.effective_user.first_name
    message_text = update.message.text

    db = get_db()
    try:
        # Get or create user
        user = progress_service.get_or_create_user(db, telegram_id, username, first_name)

        # Get or create chat session
        session = db.query(ChatSession).filter(
            ChatSession.user_id == user.id
        ).order_by(ChatSession.last_active.desc()).first()

        # Create new session if none exists or session expired
        if not session or (datetime.now(timezone.utc) - session.last_active.replace(tzinfo=timezone.utc)) > timedelta(
                hours=1):
            session = ChatSession(user_id=user.id)
            db.add(session)
            db.commit()
            db.refresh(session)

        # Save user message
        user_message = Message(
            session_id=session.id,
            sender_type="user",
            content=message_text
        )
        db.add(user_message)

        # Predict intent
        intent, confidence = intent_service.predict_intent(message_text)

        if intent == 'unknown':
            # No preset topic matched - let the LLM handle it so the bot can
            # answer any cybersecurity question, not just the ones we've scripted.
            response_text = llm_service.get_response(message_text)
        else:
            response_key = intent_service.get_response_key(intent)
            response_text = content_service.format_response(response_key)

        # Save bot message
        bot_message = Message(
            session_id=session.id,
            sender_type="bot",
            content=response_text,
            intent=intent,
            confidence=confidence
        )
        db.add(bot_message)

        # Update session
        session.last_active = datetime.now(timezone.utc)

        # Update learning progress if topic-related
        topic_map = {
            'ask_phishing': 'phishing',
            'ask_password': 'password',
            'ask_downloads': 'downloads',
            'ask_social_engineering': 'social_engineering'
        }

        if intent in topic_map:
            progress_service.update_topic_progress(db, user.id, topic_map[intent])

        db.commit()

        # Send response
        await update.message.reply_text(response_text, parse_mode='Markdown')

        logger.info(f"Message handled: user={telegram_id}, intent={intent}, confidence={confidence:.2f}")

    except Exception as e:
        logger.error(f"Error handling message: {e}")
        await update.message.reply_text(
            "Sorry, I encountered an error. Please try again or type /help for assistance."
        )
    finally:
        db.close()
