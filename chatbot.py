def get_bot_response(user_input):
    """Return a response based on predefined rules."""
    text = user_input.strip().lower()

    if any(greet in text for greet in ["hi", "hello", "hey", "good morning", "good evening"]):
        return "Hello! I am a rule-based chatbot. How can I help you today?"

    if "how are you" in text or "how r you" in text:
        return "I'm a bot, so I always feel ready to help!"

    if "your name" in text or "who are you" in text:
        return "I am a rule-based AI chatbot built with simple if-else logic."

    if "what can you do" in text or "help" in text:
        return (
            "I can answer greetings, tell you my name, explain my goal, "
            "and close when you say bye, exit, or quit."
        )

    if "goal" in text or "project" in text or "rule-based" in text:
        return (
            "My goal is to respond to predefined inputs with simple control-flow logic "
            "and run in a continuous loop until you choose to exit."
        )

    if any(word in text for word in ["bye", "exit", "quit", "see you"]):
        return "exit"

    if "thank" in text or "thanks" in text:
        return "You're welcome! I'm here to help with simple chatbot replies."

    return "I am not sure how to answer that. Try asking a greeting, 'help', or say 'bye' to exit."


def main():
    print("Project 1: Rule-Based AI Chatbot")
    print("Goal: Create a simple rule-based chatbot that responds to predefined inputs.")
    print("Type a message, or type 'bye', 'exit', or 'quit' to end the chat.")
    print("You can ask: 'hello', 'how are you', 'what is your name', or 'help'.")

    while True:
        user_input = input("You: ")
        response = get_bot_response(user_input)

        if response == "exit":
            print("Bot: Goodbye! Have a great day.")
            break

        print("Bot:", response)


if __name__ == "__main__":
    main()
