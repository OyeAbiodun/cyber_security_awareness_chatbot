from telegram import Update
from telegram.ext import ContextTypes

async def help_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /help command"""
    help_text = """*CyberWise Commands & Topics*

*Commands:*
/start - Welcome message & registration
/help - Show this help message
/quiz - Take interactive security quizzes
/progress - View your learning progress and scores

*Topics You Can Ask About:*
• Phishing and email security
• Password best practices & 2FA
• Safe file downloads
• Social engineering tactics
• Malware types & protection
• Ransomware defense
• VPN & Wi-Fi security

*Example Questions:*
• "Tell me about phishing"
• "How can I spot a phishing email?"
• "What makes a password strong?"
• "How do I download files safely?"
• "What is social engineering?"
• "Explain two factor authentication"

Just type your question and I'll help! 💬"""
    
    await update.message.reply_text(help_text, parse_mode='Markdown')
