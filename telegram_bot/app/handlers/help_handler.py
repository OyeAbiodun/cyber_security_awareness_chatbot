from telegram import Update
from telegram.ext import ContextTypes
from app.services.quiz_service import quiz_service


def _build_topics_bullets() -> str:
    lines = []
    for topic in quiz_service.get_all_topics():
        info = quiz_service.get_topic_info(topic)
        icon = info.get("icon", "•")
        title = info.get("title", topic.replace("_", " ").title())
        if title.endswith(" Quiz"):
            title = title[:-5]
        lines.append(f"{icon} {title}")
    return "\n".join(lines)


async def help_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /help command"""
    topics_block = _build_topics_bullets()
    total = len(quiz_service.get_all_topics())

    help_text = f"""*CyberWise Commands & Topics*

*Commands:*
/start - Welcome message & registration
/help - Show this help message
/quiz - Take interactive security quizzes
/progress - View your learning progress and scores

*Topics You Can Ask About ({total} Topics):*
{topics_block}

*Example Questions:*
• "Tell me about phishing"
• "How can I spot a phishing email?"
• "What makes a password strong?"
• "What is ransomware?"
• "How do I stay safe on public Wi-Fi?"
• "What is data privacy?"
• "How do I secure my phone?"

Just type your question and I'll help! 💬"""

    await update.message.reply_text(help_text, parse_mode='Markdown')
