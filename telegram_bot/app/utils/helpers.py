from typing import Optional
import re

def format_topic_name(topic: str) -> str:
    """Format topic name for display"""
    return topic.replace('_', ' ').title()

def truncate_text(text: str, max_length: int = 100) -> str:
    """Truncate text to max length with ellipsis"""
    if len(text) <= max_length:
        return text
    return text[:max_length-3] + "..."

def sanitize_markdown(text: str) -> str:
    """Escape special markdown characters"""
    special_chars = ['_', '*', '[', ']', '(', ')', '~', '`', '>', '#', '+', '-', '=', '|', '{', '}', '.', '!']
    for char in special_chars:
        text = text.replace(char, f'\\{char}')
    return text

def escape_legacy_markdown(text: str) -> str:
    """
    Escape only the characters Telegram's legacy parse_mode='Markdown' treats
    as formatting: _ (italic), * (bold), ` (code), [ (link). Unlike
    sanitize_markdown (written for MarkdownV2), legacy mode does not support
    escaping arbitrary characters like '.' or '(' - doing so would print a
    literal backslash instead of just the character. Use this on any
    user-supplied or data-file text that will be sent with parse_mode='Markdown'.
    """
    for char in ('\\', '_', '*', '`', '['):
        text = text.replace(char, f'\\{char}')
    return text

def extract_command_args(text: str) -> Optional[str]:
    """Extract arguments from command text"""
    parts = text.split(maxsplit=1)
    return parts[1] if len(parts) > 1 else None

def is_valid_topic(topic: str, valid_topics: list) -> bool:
    """Check if topic is valid"""
    return topic in valid_topics

def calculate_percentage(score: int, total: int) -> float:
    """Calculate percentage score"""
    if total == 0:
        return 0.0
    return round((score / total) * 100, 1)

def format_date(dt) -> str:
    """Format datetime for display"""
    return dt.strftime('%Y-%m-%d %H:%M')

def get_score_emoji(percentage: float) -> str:
    """Get emoji based on score percentage"""
    if percentage >= 90:
        return "🏆"
    elif percentage >= 80:
        return "⭐"
    elif percentage >= 70:
        return "👍"
    elif percentage >= 60:
        return "📚"
    else:
        return "💪"
