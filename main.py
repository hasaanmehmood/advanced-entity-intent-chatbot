from core.dialogue_manager import init_context, handle_message

def run_chatbot():
    print("Bot: Hello! I am your assistant. Type 'help' for commands or 'exit' to quit.")
    context = init_context()

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in ["exit", "quit"]:
            print("Bot: Goodbye!")
            break

        response = handle_message(user_input, context)
        print("Bot:", response)


if __name__ == "__main__":
    run_chatbot()
