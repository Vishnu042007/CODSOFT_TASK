print("🤖 Welcome to My Chatbot!")
print("Type 'bye' to exit.")

while True:
    user_input = input("You: ").lower().strip()

    if user_input == "hello" or user_input == "hi":
        print("Bot: Hello! How can I help you?")

    elif "your name" in user_input:
        print("Bot: I am a Rule-Based Chatbot.")

    elif "how are you" in user_input:
        print("Bot: I am doing great! Thanks for asking.")

    elif "python" in user_input:
        print("Bot: Python is a popular programming language.")

    elif "ai" in user_input:
        print("Bot: AI stands for Artificial Intelligence.")

    elif "help" in user_input:
        print("Bot: Sure! Tell me what you need help with.")

    elif "thank" in user_input:
        print("Bot: You're welcome!")

    elif user_input == "bye":
        print("Bot: Goodbye! Have a nice day!")
        break

    else:
        print("Bot: Sorry, I don't understand that.")
