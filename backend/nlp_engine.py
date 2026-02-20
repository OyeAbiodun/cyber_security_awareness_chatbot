import re
from typing import Dict, List, Tuple

class SimpleNLPEngine:
    """Simulated NLP engine with rule-based intent matching for cybersecurity topics"""
    
    def __init__(self):
        self.intent_patterns = {
            "greet": [
                r"\b(hi|hello|hey|good morning|good afternoon|good evening|greetings)\b",
            ],
            "ask_phishing": [
                r"\b(phishing|phish|suspicious email|fake email|scam email)\b",
                r"\b(identify phishing|recognize phishing|spot phishing)\b",
            ],
            "ask_password": [
                r"\b(password|passwords|passphrase|credentials)\b",
                r"\b(strong password|secure password|password security)\b",
            ],
            "ask_downloads": [
                r"\b(download|downloads|downloading|file download)\b",
                r"\b(safe download|malware|virus|infected file)\b",
            ],
            "ask_social_engineering": [
                r"\b(social engineering|manipulation|pretexting|baiting)\b",
                r"\b(phone scam|caller|impersonat)\b",
            ],
            "start_quiz": [
                r"\b(quiz|test|exam|assessment|evaluate)\b",
                r"\b(start quiz|take quiz|do quiz|begin quiz)\b",
            ],
            "ask_help": [
                r"\b(help|assist|guide|what can you do|how does this work)\b",
            ],
            "goodbye": [
                r"\b(bye|goodbye|see you|exit|quit|thanks|thank you)\b",
            ],
        }
        
        self.responses = {
            "greet": [
                "Welcome to CyberWise! 👋 I'm your cybersecurity awareness companion. I can help you learn about phishing, password security, safe downloads, and social engineering. What would you like to explore?",
                "Hello! Ready to boost your cybersecurity knowledge? I can teach you about various security topics or test your skills with quizzes. How can I help you today?",
            ],
            "ask_phishing": [
                "🎣 **Phishing Awareness**\n\nPhishing is a cyber attack where criminals impersonate trusted organizations to steal your sensitive information. Here are key signs to watch for:\n\n• Suspicious sender email addresses\n• Urgent or threatening language\n• Requests for personal information\n• Suspicious links (hover to check URL)\n• Poor grammar or spelling\n• Unexpected attachments\n\n**Pro tip**: When in doubt, contact the organization directly using verified contact info - never click links in suspicious emails!",
            ],
            "ask_password": [
                "🔐 **Password Hygiene Best Practices**\n\nStrong passwords are your first line of defense! Follow these guidelines:\n\n• **Length**: At least 12-16 characters\n• **Complexity**: Mix uppercase, lowercase, numbers, and symbols\n• **Uniqueness**: Use different passwords for each account\n• **Avoid**: Personal info, common words, or predictable patterns\n• **Use**: Password managers to generate and store passwords\n• **Enable**: Two-factor authentication (2FA) whenever possible\n\n**Example of a strong password**: P@ssw0rd → Tr!p2Paris$2024!",
            ],
            "ask_downloads": [
                "📥 **Safe Download Practices**\n\nProtect yourself from malware and viruses with these tips:\n\n• **Verify the source**: Only download from official websites\n• **Check URLs**: Look for HTTPS and correct domain names\n• **Scan files**: Use antivirus software before opening\n• **Verify file types**: Be suspicious of .exe, .bat, or double extensions\n• **Keep updated**: Maintain current antivirus and OS patches\n• **Be cautious**: Avoid downloading from email attachments or pop-ups\n\n**Remember**: If an offer seems too good to be true, it probably is!",
            ],
            "ask_social_engineering": [
                "🎭 **Social Engineering Defense**\n\nSocial engineering manipulates people into revealing confidential information. Common tactics:\n\n• **Phishing**: Fraudulent emails or messages\n• **Pretexting**: Creating false scenarios to gain trust\n• **Baiting**: Offering something enticing (free USB, download)\n• **Tailgating**: Following authorized people into secure areas\n• **Phone scams**: Impersonating IT support or executives\n\n**Defense strategies**:\n✓ Verify caller identity independently\n✓ Never share passwords or sensitive info over phone/email\n✓ Question unexpected requests\n✓ Trust your instincts\n✓ Report suspicious activity to IT/security team",
            ],
            "ask_help": [
                "I'm here to help you learn about cybersecurity! 🛡️\n\n**Topics I can teach you about:**\n• Phishing awareness\n• Password security\n• Safe download practices\n• Social engineering defense\n\n**Interactive features:**\n• Take quizzes to test your knowledge\n• Get scenario-based learning\n• Track your progress\n\nJust ask me about any topic, or say 'start quiz' to test your skills!",
            ],
            "goodbye": [
                "Stay safe online! 🛡️ Remember what you've learned and apply it daily. Feel free to come back anytime to refresh your knowledge!",
                "Thank you for improving your cybersecurity awareness! Keep practicing these skills. Goodbye and stay secure! 🔒",
            ],
        }
    
    def predict_intent(self, text: str) -> Tuple[str, float]:
        """Predict intent from user message"""
        text_lower = text.lower()
        
        for intent, patterns in self.intent_patterns.items():
            for pattern in patterns:
                if re.search(pattern, text_lower):
                    confidence = 0.85 + (len(re.findall(pattern, text_lower)) * 0.05)
                    return intent, min(confidence, 0.99)
        
        return "unknown", 0.3
    
    def generate_response(self, intent: str) -> str:
        """Generate response based on intent"""
        if intent in self.responses:
            import random
            return random.choice(self.responses[intent])
        else:
            return "I'm not sure I understood that. Could you ask about phishing, passwords, safe downloads, or social engineering? You can also say 'start quiz' to test your knowledge!"

nlp_engine = SimpleNLPEngine()
