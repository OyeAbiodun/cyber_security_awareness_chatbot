#!/usr/bin/env python3
import asyncio
import sys
sys.path.insert(0, '/app/backend')

from telegram import Bot

async def test_bot():
    bot = Bot(token="8212445782:AAEs-qYErrHChnfmFTCxQAIFodAK5oGOCv0")
    
    try:
        me = await bot.get_me()
        print(f"✓ Bot connected successfully!")
        print(f"  Bot name: {me.first_name}")
        print(f"  Bot username: @{me.username}")
        print(f"  Bot ID: {me.id}")
        print(f"\n🚀 Your bot is ready!")
        print(f"\n📱 To test it:")
        print(f"   1. Open Telegram")
        print(f"   2. Search for @{me.username}")
        print(f"   3. Click START or send /start")
        return True
    except Exception as e:
        print(f"✗ Error connecting to bot: {e}")
        return False

if __name__ == "__main__":
    result = asyncio.run(test_bot())
    sys.exit(0 if result else 1)
