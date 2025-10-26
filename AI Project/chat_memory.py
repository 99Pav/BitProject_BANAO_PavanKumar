"""
chat_memory.py
Manages chat memory and simple summarization.
"""

from collections import deque
from datetime import datetime

class ChatMemory:
    def __init__(self, window_size=5):
        self.window_size = window_size
        self.buffer = deque(maxlen=window_size)
        self.history = []

    def add_user(self, text):
        self.buffer.append(("User", text, datetime.now()))
        self.history.append(("User", text))

    def add_bot(self, text):
        self.buffer.append(("Bot", text, datetime.now()))
        self.history.append(("Bot", text))

    def get_context(self):
        """Return joined recent conversation as context string."""
        context = "\n".join([f"{r}: {t}" for r, t, _ in self.buffer])
        return context

    def summarize(self):
        """Simple keyword summarization."""
        words = " ".join([t for _, t, _ in self.buffer]).split()
        keywords = list({w.lower().strip(".,!?") for w in words if len(w) > 4})
        return "Summary: " + ", ".join(keywords[:10])

    def clear(self):
        self.buffer.clear()

    def export_history(self):
        lines = []
        for r, t in self.history:
            lines.append(f"{r}: {t}")
        return "\n".join(lines)
