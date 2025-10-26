"""
interface.py
Main CLI chatbot logic — fully offline and rule-based.
"""

from model_loader import SimpleChatModel
from chat_memory import ChatMemory
from utils import typing_print, save_history_to_file

def print_help():
    print("""
Commands:
/exit   - Exit chatbot
/clear  - Clear chat memory
/save   - Save chat history to file
/help   - Show available commands
""")

def main():
    model = SimpleChatModel()
    memory = ChatMemory(window_size=6)

    print("=== Local Rule-Based Chatbot ===")
    print("Type /help for commands. Type /exit to quit.\n")

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue

        # Commands
        if user_input.startswith("/"):
            cmd = user_input.lower()
            if cmd == "/exit":
                print("Exiting chatbot. Goodbye!")
                break
            elif cmd == "/clear":
                memory.clear()
                print("Memory cleared.")
                continue
            elif cmd == "/help":
                print_help()
                continue
            elif cmd == "/save":
                history = memory.export_history()
                path = save_history_to_file(history)
                print(f"Chat saved to: {path}")
                continue
            else:
                print("Unknown command. Type /help for options.")
                continue

        # Normal conversation
        memory.add_user(user_input)
        context = memory.get_context()
        response = model.generate(user_input)
        memory.add_bot(response)
        typing_print(f"Bot: {response}")

if __name__ == "__main__":
    main()
