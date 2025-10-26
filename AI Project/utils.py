"""
utils.py
Utility functions: printing with typing effect, saving chat history, etc.
"""

import time
import os
from datetime import datetime

def typing_print(text, delay=0.01):
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(delay)
    print()

def save_history_to_file(history_text):
    fname = f"chat_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(fname, "w", encoding="utf-8") as f:
        f.write(history_text)
    return os.path.abspath(fname)
