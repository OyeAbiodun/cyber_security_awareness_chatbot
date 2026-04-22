import re
from typing import Optional

def validate_telegram_id(telegram_id: int) -> bool:
    """Validate Telegram user ID"""
    return isinstance(telegram_id, int) and telegram_id > 0

def validate_username(username: str) -> bool:
    """Validate Telegram username format"""
    if not username:
        return True  # Username is optional
    # Telegram usernames: 5-32 characters, alphanumeric + underscores
    pattern = r'^[a-zA-Z0-9_]{5,32}$'
    return bool(re.match(pattern, username))

def validate_quiz_topic(topic: str) -> bool:
    """Validate quiz topic format"""
    valid_topics = ['phishing', 'password', 'downloads', 'social_engineering']
    return topic in valid_topics

def validate_answer_index(index: int, num_options: int) -> bool:
    """Validate answer index is within range"""
    return isinstance(index, int) and 0 <= index < num_options

def validate_score(score: int, total: int) -> bool:
    """Validate quiz score"""
    return isinstance(score, int) and isinstance(total, int) and 0 <= score <= total and total > 0

def sanitize_user_input(text: str, max_length: int = 500) -> str:
    """Sanitize user input text"""
    if not text:
        return ""
    
    # Remove leading/trailing whitespace
    text = text.strip()
    
    # Limit length
    if len(text) > max_length:
        text = text[:max_length]
    
    # Remove potential malicious patterns (basic)
    # In production, use more sophisticated sanitization
    text = re.sub(r'<script.*?</script>', '', text, flags=re.DOTALL | re.IGNORECASE)
    text = re.sub(r'javascript:', '', text, flags=re.IGNORECASE)
    
    return text

def validate_message_length(text: str, min_length: int = 1, max_length: int = 4096) -> bool:
    """Validate message length (Telegram limit is 4096)"""
    return min_length <= len(text) <= max_length
