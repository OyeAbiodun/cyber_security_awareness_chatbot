# CyberWise Telegram Bot

Cybersecurity awareness chatbot for Telegram with interactive quizzes and educational content.

## Features
- Interactive chat about cybersecurity topics
- 60 quiz questions across 4 topics
- Progress tracking
- Multi-platform (works alongside web app)

## Setup
1. Install dependencies: `pip install -r requirements.txt`
2. Configure `.env` with your bot token
3. Run: `python run.py`

## Usage
- `/start` - Begin interaction
- `/quiz` - Take quizzes
- `/progress` - View stats
- `/help` - Show commands

## Structure
- `app/` - Main application code
  - `handlers/` - Telegram command handlers
  - `services/` - Business logic
  - `data/` - JSON data files (content, quizzes, intents)
  - `database/` - Database models and connection
  - `utils/` - Helper functions
