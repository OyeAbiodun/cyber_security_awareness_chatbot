import json
from pathlib import Path
from typing import Dict, Optional
from app.config import config
import logging

logger = logging.getLogger(__name__)

class ContentService:
    """Service for loading and managing awareness content"""
    
    def __init__(self):
        self.content: Dict = {}
        self.load_content()
    
    def load_content(self):
        """Load awareness content from JSON file"""
        try:
            with open(config.AWARENESS_CONTENT_FILE, 'r', encoding='utf-8') as f:
                self.content = json.load(f)
            logger.info(f"Loaded {len(self.content)} content topics")
        except Exception as e:
            logger.error(f"Error loading awareness content: {e}")
            self.content = {}
    
    def get_response(self, intent: str) -> Optional[Dict]:
        """Get response for given intent"""
        return self.content.get(intent)
    
    def get_response_text(self, intent: str) -> str:
        """Get response text for given intent"""
        content = self.get_response(intent)
        if content:
            return content.get('response', 'Topic not found.')
        return "I'm not sure about that. Type /help to see what I can help you with!"
    
    def get_tips(self, intent: str) -> list:
        """Get tips for given intent"""
        content = self.get_response(intent)
        return content.get('tips', []) if content else []
    
    def get_quiz_prompt(self, intent: str) -> str:
        """Get quiz prompt for given intent"""
        content = self.get_response(intent)
        return content.get('quiz_prompt', '') if content else ''
    
    def format_response(self, intent: str) -> str:
        """Format complete response with tips and quiz prompt"""
        response_text = self.get_response_text(intent)
        tips = self.get_tips(intent)
        quiz_prompt = self.get_quiz_prompt(intent)
        
        formatted = response_text
        
        if tips:
            formatted += "\n\n💡 **Key Tips:**"
            for tip in tips[:5]:  # Limit to 5 tips for Telegram
                formatted += f"\n• {tip}"
        
        if quiz_prompt:
            formatted += f"\n\n{quiz_prompt}"
        
        return formatted

# Global instance
content_service = ContentService()
