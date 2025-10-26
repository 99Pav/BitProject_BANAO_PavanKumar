"""
model_loader.py
A lightweight "model" loader that uses simple rule-based and keyword techniques
to simulate chatbot responses — no transformers or ML models.
"""

import random
import re

class SimpleChatModel:
    def __init__(self):
        # Basic Q/A knowledge base
        self.knowledge = {
            "hello": ["Hi there!", "Hello!", "Hey! How can I help you today?"],
            "how are you": ["I'm doing great, thanks!", "Feeling awesome! How about you?"],
            "bye": ["Goodbye!", "See you later!", "Take care!"],
            "what is your name": ["I'm your local chatbot assistant."],
            "who are you": ["I'm a rule-based chatbot designed to chat locally."],
            "capital of france": ["The capital of France is Paris."],
            "capital of italy": ["The capital of Italy is Rome."],
            "weather": ["I'm not connected to the internet, but I hope it's sunny!"]
        }

    def generate(self, prompt: str) -> str:
        """
        Generate a response based on keywords and simple pattern matching.
        """
        prompt_lower = prompt.lower()

        # Match known patterns
        for key, responses in self.knowledge.items():
            if key in prompt_lower:
                return random.choice(responses)

        # Simple heuristic responses
        if "your name" in prompt_lower:
            return "I'm your local chatbot."
        if "time" in prompt_lower:
            from datetime import datetime
            return f"The current time is {datetime.now().strftime('%H:%M:%S')}."
        if "date" in prompt_lower:
            from datetime import datetime
            return f"Today’s date is {datetime.now().strftime('%Y-%m-%d')}."

        # Default fallback
        return random.choice([
            "That's interesting. Tell me more!",
            "I see. Why do you think that?",
            "Hmm, can you explain a bit more?",
            "I'm not sure about that, but I'm learning!"
        ])
