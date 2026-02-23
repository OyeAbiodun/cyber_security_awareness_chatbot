#!/bin/bash

echo "🚀 Starting CyberWise Telegram Bot..."
echo ""

cd /app/backend

# Kill any existing bot process
pkill -f "python.*telegram_bot.py" 2>/dev/null
sleep 1

# Start the bot
python telegram_bot.py &
BOT_PID=$!

echo "✓ Bot started with PID: $BOT_PID"
echo ""
echo "📱 Your bot is now running!"
echo "   Bot: @cyberwise_awareness_bot"
echo ""
echo "To test:"
echo "  1. Open Telegram app"
echo "  2. Search: @cyberwise_awareness_bot"
echo "  3. Send: /start"
echo ""
echo "To stop: kill $BOT_PID"
echo ""
