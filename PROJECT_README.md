# CyberWise - Cybersecurity Awareness Platform
## BSc Final Year Project

A comprehensive cybersecurity awareness training platform with dual deployment: **Web Application** and **Telegram Bot**.

---

## 🎯 Project Overview

CyberWise educates users about cybersecurity through:
- Interactive chatbot conversations
- 60 comprehensive quiz questions
- Progress tracking and analytics
- Multi-platform accessibility (Web + Telegram)

### Topics Covered:
1. 🎣 **Phishing Awareness** - Email security and scam detection
2. 🔐 **Password Security** - Strong passwords, 2FA, password managers
3. 📥 **Safe Downloads** - Malware prevention, file safety
4. 🎭 **Social Engineering** - Manipulation tactics and defense

---

## 📁 Project Structure

```
/app/
├── web_app/                    # Web Application (React + FastAPI)
│   ├── backend/
│   │   ├── server.py          # FastAPI server
│   │   ├── database.py        # MongoDB/SQLite models
│   │   ├── auth.py            # JWT authentication
│   │   ├── nlp_engine.py      # NLP intent matching
│   │   └── quiz_data.py       # Quiz questions (Python)
│   │
│   └── frontend/
│       ├── src/
│       │   ├── pages/         # React pages
│       │   ├── components/    # UI components
│       │   └── contexts/      # State management
│       └── package.json
│
└── telegram_bot/              # Telegram Bot (Modular Architecture)
    ├── app/
    │   ├── main.py            # Entry point
    │   ├── telegram_bot.py    # Bot setup
    │   ├── config.py          # Configuration
    │   │
    │   ├── handlers/          # Command handlers
    │   │   ├── start_handler.py
    │   │   ├── help_handler.py
    │   │   ├── quiz_handler.py
    │   │   ├── progress_handler.py
    │   │   └── message_handler.py
    │   │
    │   ├── services/          # Business logic
    │   │   ├── content_service.py      # Educational content
    │   │   ├── quiz_service.py         # Quiz management
    │   │   ├── intent_service.py       # NLP intent matching
    │   │   └── progress_service.py     # User progress
    │   │
    │   ├── data/              # JSON data files
    │   │   ├── awareness_content.json  # All educational responses
    │   │   ├── quiz_data.json          # 60 quiz questions
    │   │   └── intents.json            # NLP patterns
    │   │
    │   ├── database/          # Database layer
    │   │   ├── db.py          # Connection
    │   │   └── models.py      # SQLAlchemy models
    │   │
    │   └── utils/             # Helper functions
    │       ├── helpers.py
    │       └── validators.py
    │
    ├── tests/                 # Unit tests
    ├── requirements.txt       # Python dependencies
    ├── .env                   # Environment variables
    ├── README.md             # Bot documentation
    └── run.py                # Startup script
```

---

## 🚀 Getting Started

### Web Application

```bash
# Backend
cd /app/web_app/backend
pip install -r requirements.txt
python server.py

# Frontend
cd /app/web_app/frontend
yarn install
yarn start
```

Access at: `http://localhost:3000`

### Telegram Bot

```bash
cd /app/telegram_bot
pip install -r requirements.txt
python run.py
```

Then search for `@cyberwise_awareness_bot` on Telegram.

---

See complete documentation in `/app/README.md`
