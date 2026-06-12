def chatbot():
    print("Welcome to Simple Chatbot!")
    print("Type 'bye' to end the conversation.")

    while True:
        user_input = input("You: ").lower()

        if user_input == "hello":
            print("Bot: Hi!")

        elif user_input == "hi":
            print("Bot: Hello! Nice to meet you.")

        elif user_input == "how are you":
            print("Bot: I'm fine, thanks!")

        elif user_input == "what is your name":
            print("Bot: My name is ChatBot.")

        elif user_input == "who created you":
            print("Bot: I was created using Python.")

        elif user_input == "good morning":
            print("Bot: Good morning! Have a great day!")

        elif user_input == "good evening":
            print("Bot: Good evening!")

        elif user_input == "thank you":
            print("Bot: You're welcome!")

        elif user_input == "what can you do":
            print("Bot: I can answer simple questions and chat with you.")

        elif user_input == "bye":
            print("Bot: Goodbye!")

        elif user_input == "tell me a joke":
            print("Bot: Why do programmers prefer dark mode? Because light attracts bugs!")

        elif user_input == "are you a robot":
            print("Bot: Yes, I'm a friendly chatbot created using Python.")

            break

        else:
            print("Bot: Sorry, I don't understand that.")

chatbot()
