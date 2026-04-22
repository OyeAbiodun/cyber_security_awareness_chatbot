#!/usr/bin/env python3
"""
CyberWise Telegram Bot Runner
Quick start script for the bot
"""

import sys
from pathlib import Path

# Add app directory to path
sys.path.insert(0, str(Path(__file__).parent))

from app.main import main

if __name__ == '__main__':
    main()
