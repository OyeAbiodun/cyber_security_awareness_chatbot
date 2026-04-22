# CyberWise — Cybersecurity Awareness Chatbot (BSc Final Year Project)

## Original Problem Statement
Build a cybersecurity awareness chatbot that improves user awareness through:
- Python backend
- Rule-based NLP (custom, Dialogflow or Rasa)
- Chat deployment on WhatsApp or Telegram (Telegram first)
- Simple login to track individual progress
- Educational/friendly UI
- Interactive modules: quizzes, scenario-based learning, tips covering phishing,
  password hygiene, safe downloads, social engineering — later expanded to 10 topics

## Target Users
- University students (primary)
- General public seeking cybersecurity awareness

## Architecture
```
/app/
├── web_app/
│   ├── backend/   → symlink to /app/backend   (supervisor-managed, FastAPI)
│   └── frontend/  → symlink to /app/frontend  (supervisor-managed, React)
├── backend/       # FastAPI + SQLite + SQLAlchemy + JWT
├── frontend/      # React + Tailwind
└── telegram_bot/  # standalone python-telegram-bot daemon
    ├── run.py
    └── app/
        ├── handlers/   # start, chat, quiz, progress
        ├── services/   # intent, content, quiz, progress
        ├── database/   # its own SQLite DB
        └── data/
            ├── intents.json
            ├── awareness_content.json
            └── quiz_data.json
```
Supervisor config is READ-ONLY and still points to `/app/backend` + `/app/frontend`.
`/app/web_app/{backend,frontend}` are symlinks so both naming schemes work.

## Data Model (SQLAlchemy)
- User (id, username, email, password_hash, created_at)
- ChatSession / Message
- QuizAttempt (topic, score, total, completed_at)
- LearningProgress (topic, best_score, attempts)

## 3rd Party Integrations
- Telegram Bot API (`python-telegram-bot`) — token stored in telegram_bot env
  - Bot handle: `@cyberwise_awareness_bot`

## 10 Topics (complete)
phishing, password, downloads, social_engineering, two_factor_auth, malware,
ransomware, vpn_wifi, **data_privacy**, **mobile_security**

## Changelog
### 2026-04-22
- ✅ Added 4 new quiz sets (15 Qs each) for: ransomware, vpn_wifi, data_privacy, mobile_security
- ✅ Quiz data now covers all 10 topics × 15 questions = **150 total questions**
  (exceeds the 120 requested)
- ✅ Added awareness content for `data_privacy` and `mobile_security`
- ✅ Added NLP intents `ask_data_privacy` and `ask_mobile_security` so free-text chat
  routes to the new content
- ✅ Fixed backend import bug: added missing `get_quiz()` / `get_all_topics()` helpers
  in `/app/backend/quiz_data.py` (backend was 500-ing on import)
- ✅ Web app restructure: `/app/web_app/backend` and `/app/web_app/frontend` are now
  symlinks to the supervisor-managed originals (no duplication, both paths work)
- ✅ Regression tests at `/app/tests/test_telegram_quiz_data.py`
- ✅ Telegram bot restarted and confirmed to load all 10 topics

## Health Check
- Backend: RUNNING ✅ (`/api/topics` returns 200)
- Frontend: RUNNING ✅ (smoke screenshot verified)
- Telegram bot: RUNNING ✅ (polling Telegram successfully; 10 topics loaded)

## Roadmap
### P1
- [ ] Integrate WhatsApp Business API (part of original PRD methodology)
- [ ] Web UI: show new topics (data_privacy, mobile_security) in quiz/topic listing
  (currently the `/api/topics` endpoint only hardcodes 4 topics — needs to be
  expanded or dynamically generated from `QUIZ_DATA`)
- [ ] Add scenario-based learning module (interactive "what would you do?" mini-stories)

### P2
- [ ] Dashboard: per-topic progress visualization for web + telegram users
- [ ] Export progress report (PDF) for students to attach to project submission
- [ ] Admin view: aggregated awareness metrics across users

### Backlog
- [ ] Unify or mirror user progress between web app and Telegram bot (user requested
  to keep separate DBs for now — can revisit)
- [ ] Spaced-repetition retention quizzes
- [ ] Localization (multi-language support)
