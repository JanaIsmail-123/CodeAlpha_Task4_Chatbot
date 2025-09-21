# chatbot.py


import re
import random
import datetime
import sys

# Small set of canned responses
RESPONSES = {
    "greeting": ["Hi!", "Hello!", "Hey there!"],
    "how_are_you": ["I'm a small Python chatbot — ready to help!", "Doing great — thanks! How can I help?"],
    "goodbye": ["Goodbye! Take care!", "See you soon!"],
    "thanks": ["You're welcome!", "No problem!"],
    "fallback": ["Sorry, I didn't understand that. Type 'help' to see commands."]
}


def respond(user_input: str) -> str:
    """Return a response string for the given user input (simple rule-based)."""
    s = user_input.lower().strip()

    # Greetings
    if re.search(r'\b(hi|hello|hey|good (morning|afternoon|evening))\b', s):
        return random.choice(RESPONSES["greeting"])

    # How are you
    if re.search(r"\b(how are you|how's it going|how are u|how r u)\b", s):
        return random.choice(RESPONSES["how_are_you"])

    # Thanks
    if re.search(r'\b(thank you|thanks|thx)\b', s):
        return random.choice(RESPONSES["thanks"])

    # Name / identity
    if re.search(r'\b(who are you|what is your name|name)\b', s):
        return "I'm a simple Python chatbot built for the CodeAlpha internship. You can call me 'Bot'."

    # Time
    if re.search(r'\b(time|what time|current time)\b', s):
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return f"The current time is {now}."

    # Help / commands
    if re.search(r'\b(help|commands|what can you do)\b', s):
        return ("Commands:\n"
                "- greetings (hello/hi)\n"
                "- 'how are you'\n"
                "- 'time' -> shows current time\n"
                "- 'name' -> bot identity\n"
                "- 'save' -> mark conversation to be saved on exit\n"
                "- 'export filename.txt' -> save conversation immediately\n"
                "- 'exit' or 'bye' -> quit")

    # Goodbye / exit
    if re.search(r'\b(bye|goodbye|see you|exit|quit)\b', s):
        return random.choice(RESPONSES["goodbye"])

    # Fallback
    return random.choice(RESPONSES["fallback"])


def main():
    print("🤖 Simple Chatbot (type 'help' for commands, 'exit' to quit).")
    conversation = []  # keep conversation log
    save_on_exit = False

    while True:
        try:
            user = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nExiting chatbot.")
            break

        if user == "":
            continue

        conversation.append(f"You: {user}")

        # 'export' command: export immediately
        if user.lower().startswith("export"):
            parts = user.split(maxsplit=1)
            filename = parts[1] if len(parts) > 1 else "chat_export.txt"
            with open(filename, "w", encoding="utf-8") as f:
                f.write("\n".join(conversation))
            msg = f"Conversation exported to {filename}"
            print("Bot:", msg)
            conversation.append("Bot: " + msg)
            continue

        # 'save' command: mark to save on exit
        if user.lower() == "save":
            save_on_exit = True
            msg = "I will save this conversation when you exit (to chat_log.txt)."
            print("Bot:", msg)
            conversation.append("Bot: " + msg)
            continue

        # normal handling / exit
        response = respond(user)
        print("Bot:", response)
        conversation.append("Bot: " + response)

        if user.lower() in ("exit", "quit", "bye", "goodbye"):
            break

    # Save on exit if requested
    if save_on_exit:
        filename = "chat_log.txt"
        with open(filename, "w", encoding="utf-8") as f:
            f.write("\n".join(conversation))
        print(f"📁 Conversation saved to {filename}")


if __name__ == "__main__":
    main()
