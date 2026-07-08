import random
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes, CallbackQueryHandler
from app.services.quiz_service import quiz_service
from app.services.progress_service import progress_service
from app.database.db import get_db
from app.utils.helpers import escape_legacy_markdown
import logging

logger = logging.getLogger(__name__)

# User quiz state storage (in production, use Redis or database)
user_quiz_state = {}


async def quiz_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /quiz command - show topic selection"""
    topics = quiz_service.get_all_topics()

    keyboard = []
    for topic in topics:
        info = quiz_service.get_topic_info(topic)
        title = info.get('title', topic)
        if title.endswith(' Quiz'):
            title = title[:-5]
        keyboard.append([InlineKeyboardButton(title, callback_data=f"quiz_{topic}")])

    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "*Choose a Quiz Topic:*\n\nSelect the cybersecurity topic you want to test your knowledge on:",
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )


async def quiz_callback_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle quiz-related button callbacks"""
    query = update.callback_query
    await query.answer()

    telegram_id = update.effective_user.id
    data = query.data

    # Start quiz
    if data.startswith('quiz_'):
        topic = data.replace('quiz_', '')
        await start_quiz(query, telegram_id, topic)

    # Answer question
    elif data.startswith('answer_'):
        await handle_answer(query, telegram_id, data)

    # Next question
    elif data.startswith('next_'):
        await next_question(query, telegram_id)


async def start_quiz(query, telegram_id: int, topic: str):
    """Start a quiz for given topic"""
    quiz = quiz_service.get_quiz(topic)

    if not quiz:
        await query.edit_message_text("Quiz not found! Use /quiz to try again.")
        return

    # Initialize user state
    user_quiz_state[telegram_id] = {
        'topic': topic,
        'current_question_id': 1,
        'score': 0,
        'total_questions': len(quiz['questions'])
    }

    # Send first question
    await send_question(query, telegram_id)


async def send_question(query, telegram_id: int):
    """Send current question to user"""
    state = user_quiz_state.get(telegram_id)
    if not state:
        await query.edit_message_text("Quiz session expired. Use /quiz to start again.")
        return

    topic = state['topic']
    question_id = state['current_question_id']

    question = quiz_service.get_question(topic, question_id)
    if not question:
        await query.edit_message_text("Question not found. Use /quiz to try again.")
        return

    # Get quiz info
    info = quiz_service.get_topic_info(topic)

    # Shuffle option order so the correct answer isn't always in the same
    # position. Track the shuffled correct index in state for handle_answer.
    original_options = question['options']
    order = list(range(len(original_options)))
    random.shuffle(order)
    shuffled_options = [original_options[i] for i in order]
    state['shuffled_correct_index'] = order.index(question['correct_answer'])

    # Format question - include full options in message body so they aren't truncated
    # (dynamic content is escaped since quiz text may contain characters like
    # underscores that would otherwise break Telegram's MarkdownV2 parser)
    question_text = f"*{escape_legacy_markdown(info['title'])}*\n\n"
    question_text += f"*Question {question_id}/{state['total_questions']}*\n\n"
    question_text += f"{escape_legacy_markdown(question['question'])}\n\n"
    for idx, option in enumerate(shuffled_options):
        question_text += f"*{chr(65 + idx)}.* {escape_legacy_markdown(option)}\n\n"
    question_text += "_Tap your answer below:_"

    # Create compact letter-only buttons (Telegram truncates long button labels)
    keyboard = []
    row = []
    for idx, _ in enumerate(shuffled_options):
        callback_data = f"answer_{telegram_id}_{question_id}_{idx}"
        row.append(InlineKeyboardButton(chr(65 + idx), callback_data=callback_data))
    keyboard.append(row)

    reply_markup = InlineKeyboardMarkup(keyboard)

    await query.edit_message_text(
        question_text,
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )


async def handle_answer(query, telegram_id: int, data: str):
    """Handle user's answer to a question"""
    parts = data.split('_')
    question_id = int(parts[2])
    answer_index = int(parts[3])

    state = user_quiz_state.get(telegram_id)
    if not state:
        await query.edit_message_text("Quiz session expired. Use /quiz to start again.")
        return

    topic = state['topic']

    # Check correctness against the shuffled position stored when the question
    # was sent (the underlying quiz data always has correct_answer at a fixed
    # index, but we display options in randomized order per attempt).
    question = quiz_service.get_question(topic, question_id)
    explanation = question.get('explanation', '') if question else ''
    is_correct = answer_index == state.get('shuffled_correct_index')

    if is_correct:
        state['score'] += 1

    # Show explanation (use ✓ / ✗ for clear, professional pass/fail feedback)
    marker = "✓" if is_correct else "✗"
    label = "Correct" if is_correct else "Not quite right"
    result_text = f"{marker} *{label}*\n\n"
    result_text += f"*Explanation:*\n{escape_legacy_markdown(explanation)}\n\n"
    result_text += f"*Your Score: {state['score']}/{state['total_questions']}*"

    # Check if more questions
    state['current_question_id'] += 1

    if state['current_question_id'] <= state['total_questions']:
        # More questions available
        keyboard = [[InlineKeyboardButton("Next Question", callback_data=f"next_{telegram_id}")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(result_text, reply_markup=reply_markup, parse_mode='Markdown')
    else:
        # Quiz complete
        await complete_quiz(query, telegram_id, state)


async def next_question(query, telegram_id: int):
    """Move to next question"""
    await send_question(query, telegram_id)


async def complete_quiz(query, telegram_id: int, state: dict):
    """Complete quiz and save results"""
    topic = state['topic']
    score = state['score']
    total = state['total_questions']

    # Save to database
    db = get_db()
    try:
        user = progress_service.get_or_create_user(db, telegram_id)
        progress_service.record_quiz_attempt(db, user.id, topic, score, total)
    except Exception as e:
        logger.error(f"Error saving quiz results: {e}")
    finally:
        db.close()

    # Get summary
    summary = quiz_service.get_quiz_summary(topic, score, total)

    await query.edit_message_text(summary, parse_mode='Markdown')

    # Clean up state
    if telegram_id in user_quiz_state:
        del user_quiz_state[telegram_id]

    logger.info(f"Quiz completed: user={telegram_id}, topic={topic}, score={score}/{total}")
