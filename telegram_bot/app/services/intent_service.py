import json
from typing import Dict, List, Optional
from app.config import config
import logging

logger = logging.getLogger(__name__)

class IntentService:
    """Service for intent recognition from user messages"""
    
    def __init__(self):
        self.intents: Dict = {}
        self.load_intents()
    
    def load_intents(self):
        """Load intent patterns from JSON file"""
        try:
            with open(config.INTENTS_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.intents = data.get('intents', [])
            logger.info(f"Loaded {len(self.intents)} intent patterns")
        except Exception as e:
            logger.error(f"Error loading intents: {e}")
            self.intents = []
    
    def predict_intent(self, text: str) -> tuple[str, float]:
        """
        Predict intent from user message
        Returns: (intent_name, confidence)
        """
        text_lower = text.lower()
        
        # Check each intent's patterns
        for intent_data in self.intents:
            intent_name = intent_data.get('intent')
            patterns = intent_data.get('patterns', [])
            
            # Check if any pattern matches
            for pattern in patterns:
                if pattern.lower() in text_lower:
                    # Simple confidence based on pattern length
                    confidence = min(0.85 + (len(pattern) * 0.01), 0.99)
                    return intent_name, confidence
        
        # Default to unknown intent
        return 'unknown', 0.3
    
    def get_response_key(self, intent: str) -> str:
        """Get response key for given intent"""
        for intent_data in self.intents:
            if intent_data.get('intent') == intent:
                return intent_data.get('response_key', intent)
        return intent

# Global instance
intent_service = IntentService()
