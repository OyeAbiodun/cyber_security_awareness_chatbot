import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
BASE_DIR = Path(__file__).parent.parent
load_dotenv(BASE_DIR / '.env')


class Config:
    """Configuration class for Telegram bot"""

    # Telegram Bot Token
    TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
    if not TELEGRAM_BOT_TOKEN:
        raise RuntimeError("TELEGRAM_BOT_TOKEN is not set. Add it to telegram_bot/.env")

    # Used by app/services/llm_service.py to answer questions outside the preset topics
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

    # Database
    DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///./cybersecurity_bot.db')

    # Data file paths
    DATA_DIR = BASE_DIR / 'app' / 'data'
    AWARENESS_CONTENT_FILE = DATA_DIR / 'awareness_content.json'
    QUIZ_DATA_FILE = DATA_DIR / 'quiz_data.json'
    INTENTS_FILE = DATA_DIR / 'intents.json'

    # Bot settings
    MAX_QUIZ_QUESTIONS = 15
    SESSION_TIMEOUT_HOURS = 1

    # Logging
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'


config = Config()
