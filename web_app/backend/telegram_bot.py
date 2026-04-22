import asyncio
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, ContextTypes, filters
from sqlalchemy.orm import Session
from database import SessionLocal, User, ChatSession, Message, QuizAttempt, LearningProgress
from nlp_engine import nlp_engine
from quiz_data import get_quiz, get_all_topics
from auth import get_password_hash
from datetime import datetime, timezone
import os

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

TELEGRAM_TOKEN = os.environ.get('TELEGRAM_BOT_TOKEN', '8212445782:AAEs-qYErrHChnfmFTCxQAIFodAK5oGOCv0')

# User state management
user_states = {}

def get_db():
    db = SessionLocal()
    try:
        return db
    finally:
        pass

def get_or_create_user(telegram_id: int, username: str, db: Session):
    """Get or create user based on Telegram ID"""
    user = db.query(User).filter(User.username == f"tg_{telegram_id}").first()
    
    if not user:
        user = User(
            username=f"tg_{telegram_id}",
            email=f"tg_{telegram_id}@telegram.user",
            password_hash=get_password_hash(f"telegram_{telegram_id}")
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        logger.info(f"Created new user for Telegram ID: {telegram_id}")
    
    return user

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send welcome message when /start is issued."""
    telegram_id = update.effective_user.id
    username = update.effective_user.username or f"User{telegram_id}"
    
    db = get_db()
    user = get_or_create_user(telegram_id, username, db)
    db.close()
    
    welcome_text = f"""🛡️ *Welcome to CyberWise!*

Hello {update.effective_user.first_name}! I'm your cybersecurity awareness companion.

*What I Can Help You With:*
🎣 Phishing Awareness
🔐 Password Security
📥 Safe Downloads
👥 Social Engineering Defense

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

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send help message."""
    help_text = """*CyberWise Commands:*

/start - Welcome message
/quiz - Start an interactive quiz
/progress - View your learning progress
/help - Show this help message

*Topics You Can Ask About:*
• Phishing and email security
• Password best practices
• Safe file downloads
• Social engineering tactics

*Example Questions:*
• "How can I spot a phishing email?"
• "What makes a password strong?"
• "How do I download files safely?"

Just type your question and I'll help! 💬"""
    
    await update.message.reply_text(help_text, parse_mode='Markdown')

async def quiz_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Start quiz selection."""
    keyboard = [
        [InlineKeyboardButton("🎣 Phishing Awareness", callback_data="quiz_phishing")],
        [InlineKeyboardButton("🔐 Password Hygiene", callback_data="quiz_password")],
        [InlineKeyboardButton("📥 Safe Downloads", callback_data="quiz_downloads")],
        [InlineKeyboardButton("👥 Social Engineering", callback_data="quiz_social_engineering")]
    ]
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "*Choose a Quiz Topic:*\n\nSelect the cybersecurity topic you want to test your knowledge on:",
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )

async def progress_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show user progress."""
    telegram_id = update.effective_user.id
    db = get_db()
    
    user = db.query(User).filter(User.username == f"tg_{telegram_id}").first()
    
    if not user:
        await update.message.reply_text("Please use /start first to register!")
        db.close()
        return
    
    # Get quiz attempts
    quiz_attempts = db.query(QuizAttempt).filter(
        QuizAttempt.user_id == user.id
    ).order_by(QuizAttempt.completed_at.desc()).all()
    
    # Get learning progress
    progress = db.query(LearningProgress).filter(
        LearningProgress.user_id == user.id
    ).all()
    
    total_messages = db.query(Message).join(ChatSession).filter(
        ChatSession.user_id == user.id
    ).count()
    
    db.close()
    
    # Build progress message
    progress_text = f"""📊 *Your Learning Progress*

*Statistics:*
💬 Messages: {total_messages}
🏆 Quizzes Completed: {len(quiz_attempts)}
📚 Topics Explored: {len(progress)}/4
"""
    
    if quiz_attempts:
        avg_score = sum(qa.score / qa.total_questions for qa in quiz_attempts) / len(quiz_attempts) * 100
        progress_text += f"⭐ Average Score: {avg_score:.1f}%\n\n"
        
        progress_text += "*Recent Quiz Results:*\n"
        for qa in quiz_attempts[:3]:
            percentage = (qa.score / qa.total_questions) * 100
            topic_name = qa.topic.replace('_', ' ').title()
            progress_text += f"• {topic_name}: {qa.score}/{qa.total_questions} ({percentage:.0f}%)\n"
    else:
        progress_text += "\n🎯 Take your first quiz with /quiz\n"
    
    progress_text += "\n💪 Keep learning and stay secure!"
    
    await update.message.reply_text(progress_text, parse_mode='Markdown')

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle regular text messages."""
    telegram_id = update.effective_user.id
    username = update.effective_user.username or f"User{telegram_id}"
    message_text = update.message.text
    
    db = get_db()
    user = get_or_create_user(telegram_id, username, db)
    
    # Get or create chat session
    session = db.query(ChatSession).filter(
        ChatSession.user_id == user.id
    ).order_by(ChatSession.last_active.desc()).first()
    
    if not session:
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
    
    # Get bot response
    intent, confidence = nlp_engine.predict_intent(message_text)
    response_text = nlp_engine.generate_response(intent)
    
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
    
    # Track learning progress
    if intent in ["ask_phishing", "ask_password", "ask_downloads", "ask_social_engineering"]:
        topic_map = {
            "ask_phishing": "phishing",
            "ask_password": "password",
            "ask_downloads": "downloads",
            "ask_social_engineering": "social_engineering"
        }
        topic = topic_map[intent]
        
        progress = db.query(LearningProgress).filter(
            LearningProgress.user_id == user.id,
            LearningProgress.topic == topic
        ).first()
        
        if not progress:
            progress = LearningProgress(
                user_id=user.id,
                topic=topic
            )
            db.add(progress)
        else:
            progress.last_accessed = datetime.now(timezone.utc)
    
    db.commit()
    db.close()
    
    # Send response
    await update.message.reply_text(response_text, parse_mode='Markdown')
    
    # Suggest quiz if topic-related
    if intent in ["ask_phishing", "ask_password", "ask_downloads", "ask_social_engineering"]:
        keyboard = [[InlineKeyboardButton("📝 Take a Quiz on This Topic", callback_data=f"quiz_{topic}")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await update.message.reply_text(
            "Want to test your knowledge?",
            reply_markup=reply_markup
        )

async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle button callbacks."""
    query = update.callback_query
    await query.answer()
    
    telegram_id = update.effective_user.id
    data = query.data
    
    # Quiz selection
    if data.startswith('quiz_'):
        topic = data.replace('quiz_', '')
        await start_quiz(query, context, telegram_id, topic)
    
    # Quiz answer
    elif data.startswith('answer_'):
        await handle_quiz_answer(query, context, telegram_id, data)

async def start_quiz(query, context, telegram_id, topic):
    """Start a quiz for the given topic."""
    quiz = get_quiz(topic)
    
    if not quiz:
        await query.edit_message_text("Quiz not found! Use /quiz to try again.")
        return
    
    # Initialize user state
    user_states[telegram_id] = {
        'quiz_topic': topic,
        'current_question': 0,
        'score': 0,
        'total_questions': len(quiz['questions'])
    }
    
    await send_quiz_question(query, telegram_id, quiz)

async def send_quiz_question(query, telegram_id, quiz):
    """Send the current quiz question."""
    state = user_states[telegram_id]
    question_idx = state['current_question']
    question = quiz['questions'][question_idx]
    
    question_text = f"""*{quiz['title']}*

*Question {question_idx + 1}/{state['total_questions']}*

{question['question']}

*Choose your answer:*"""
    
    # Create option buttons
    keyboard = []
    for idx, option in enumerate(question['options']):
        label = f"{chr(65 + idx)}. {option[:50]}{'...' if len(option) > 50 else ''}"
        callback_data = f"answer_{telegram_id}_{question['id']}_{idx}"
        keyboard.append([InlineKeyboardButton(label, callback_data=callback_data)])
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(
        question_text,
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )

async def handle_quiz_answer(query, context, telegram_id, data):
    """Handle quiz answer submission."""
    parts = data.split('_')
    question_id = int(parts[2])
    answer_idx = int(parts[3])
    
    state = user_states.get(telegram_id)
    if not state:
        await query.edit_message_text("Quiz session expired. Use /quiz to start again.")
        return
    
    topic = state['quiz_topic']
    quiz = get_quiz(topic)
    question = quiz['questions'][state['current_question']]
    
    # Check if answer is correct
    is_correct = answer_idx == question['correct']
    if is_correct:
        state['score'] += 1
    
    # Show explanation
    result_emoji = "✅" if is_correct else "❌"
    result_text = f"""{result_emoji} *{'Correct!' if is_correct else 'Not quite right'}*

*Explanation:*
{question['explanation']}

*Your Score: {state['score']}/{state['total_questions']}*"""
    
    # Check if more questions
    state['current_question'] += 1
    
    if state['current_question'] < state['total_questions']:
        # More questions available
        keyboard = [[InlineKeyboardButton("➡️ Next Question", callback_data=f"next_{telegram_id}")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(result_text, reply_markup=reply_markup, parse_mode='Markdown')
        
        # Auto-send next question after a moment
        await asyncio.sleep(2)
        await send_quiz_question(query, telegram_id, quiz)
    else:
        # Quiz complete
        await complete_quiz(query, telegram_id, state, topic)

async def complete_quiz(query, telegram_id, state, topic):
    """Complete the quiz and save results."""
    db = get_db()
    user = db.query(User).filter(User.username == f"tg_{telegram_id}").first()
    
    if user:
        # Save quiz attempt
        quiz_attempt = QuizAttempt(
            user_id=user.id,
            topic=topic,
            score=state['score'],
            total_questions=state['total_questions']
        )
        db.add(quiz_attempt)
        
        # Update learning progress
        progress = db.query(LearningProgress).filter(
            LearningProgress.user_id == user.id,
            LearningProgress.topic == topic
        ).first()
        
        if not progress:
            progress = LearningProgress(
                user_id=user.id,
                topic=topic,
                completed=True
            )
            db.add(progress)
        else:
            progress.completed = True
            progress.last_accessed = datetime.now(timezone.utc)
        
        db.commit()
    
    db.close()
    
    # Calculate percentage
    percentage = (state['score'] / state['total_questions']) * 100
    
    # Completion message
    completion_text = f"""🎉 *Quiz Complete!*

*Final Score: {state['score']}/{state['total_questions']} ({percentage:.0f}%)*

{'🏆 Excellent work!' if percentage >= 80 else '💪 Good effort! Review and try again!' if percentage >= 60 else '📚 Keep learning and retry!'}

Use /quiz to try another topic!
Use /progress to see your overall progress."""
    
    keyboard = [[InlineKeyboardButton("📊 View Progress", callback_data="show_progress")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(completion_text, reply_markup=reply_markup, parse_mode='Markdown')
    
    # Clean up state
    del user_states[telegram_id]

def main():
    """Start the Telegram bot."""
    application = Application.builder().token(TELEGRAM_TOKEN).build()
    
    # Command handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("quiz", quiz_command))
    application.add_handler(CommandHandler("progress", progress_command))
    
    # Message handler
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Button callback handler
    application.add_handler(CallbackQueryHandler(button_callback))
    
    # Start the bot
    logger.info("Starting CyberWise Telegram Bot...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()
