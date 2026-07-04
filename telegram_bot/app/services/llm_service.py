"""
LLM fallback for cybersecurity questions the rule-based intent_service doesn't recognize.

Requires OPENAI_API_KEY to be set in telegram_bot/.env
"""
import logging
from openai import OpenAI
from app.config import config

logger = logging.getLogger(__name__)

_client = None


def _get_client():
    global _client
    if _client is None:
        if not config.OPENAI_API_KEY:
            raise RuntimeError("OPENAI_API_KEY is not set. Add it to telegram_bot/.env")
        _client = OpenAI(api_key=config.OPENAI_API_KEY)
    return _client


SYSTEM_PROMPT = (
    "You are CyberWise, a friendly cybersecurity awareness assistant chatting with "
    "users on Telegram. Answer questions about phishing, malware, passwords, safe "
    "browsing, social engineering, ransomware, VPNs, two-factor authentication, "
    "data privacy, mobile device security, and general cyber hygiene in clear, "
    "simple language for a non-technical audience.\n\n"
    "Guidelines:\n"
    "- Keep answers concise: roughly 4-8 sentences, or a short bullet list.\n"
    "- Use plain language, avoid unexplained jargon.\n"
    "- If the question is unrelated to cybersecurity, briefly say so and steer the "
    "user back to security topics.\n"
    "- Never provide step-by-step instructions for carrying out attacks, writing "
    "malware, or bypassing security controls, even if framed as 'educational' or "
    "'for testing'. Explain concepts and defenses instead.\n"
    "- Mention that the user can type /quiz to test their knowledge only when it "
    "naturally fits, not on every message."
)


class LLMService:
    """Generates dynamic answers for cybersecurity questions outside the preset intents."""

    def get_response(self, user_message: str) -> str:
        try:
            client = _get_client()
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                max_tokens=500,
                temperature=0.4,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_message},
                ],
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            logger.error(f"LLM fallback failed: {e}")
            return (
                "I'm not sure I understood that. Could you ask about phishing, "
                "passwords, malware, safe downloads, or social engineering? "
                "You can also type /quiz to test your knowledge!"
            )


# Global instance
llm_service = LLMService()
