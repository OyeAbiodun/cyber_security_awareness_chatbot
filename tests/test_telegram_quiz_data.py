"""Regression tests for Telegram bot data files."""
import json
from pathlib import Path

DATA = Path("/app/telegram_bot/app/data")
EXPECTED_TOPICS = {
    "phishing", "password", "downloads", "social_engineering",
    "two_factor_auth", "malware", "ransomware", "vpn_wifi",
    "data_privacy", "mobile_security",
}


def test_quiz_data_has_10_topics_with_15_questions_each():
    data = json.loads((DATA / "quiz_data.json").read_text())
    assert set(data.keys()) == EXPECTED_TOPICS, f"topics={set(data.keys())}"
    for topic, payload in data.items():
        assert "questions" in payload, topic
        assert len(payload["questions"]) == 15, f"{topic} has {len(payload['questions'])} questions"
        # schema
        for q in payload["questions"]:
            assert {"id", "question", "options", "correct_answer", "explanation"} <= set(q.keys())
            assert len(q["options"]) == 4
            assert 0 <= q["correct_answer"] < 4


def test_awareness_has_new_topics():
    data = json.loads((DATA / "awareness_content.json").read_text())
    for t in ("data_privacy", "mobile_security", "ransomware", "vpn_wifi"):
        assert t in data, t
        assert "response" in data[t]
        assert "tips" in data[t]


def test_intents_include_new_intents():
    data = json.loads((DATA / "intents.json").read_text())
    intents = {i["intent"] for i in data["intents"]}
    assert "ask_data_privacy" in intents
    assert "ask_mobile_security" in intents
    assert "ask_ransomware" in intents
    assert "ask_vpn" in intents


if __name__ == "__main__":
    test_quiz_data_has_10_topics_with_15_questions_each()
    test_awareness_has_new_topics()
    test_intents_include_new_intents()
    print("All tests passed")
