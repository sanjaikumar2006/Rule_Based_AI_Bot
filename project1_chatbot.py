# Rule-Based AI Chatbot
# This chatbot responds to a few predefined user inputs using simple if-elif-else logic.

print("🤖 Rule-Based AI Chatbot")
print("Type 'bye', 'exit', or 'quit' to stop the chatbot.\n")

while True:
    user_input = input("You: ").strip().lower()

    if user_input in ["hi", "hello", "hey"]:
        print("Bot: Hello! Nice to meet you.")
    elif user_input in ["bye", "exit", "quit"]:
        print("Bot: Goodbye! Have a great day.")
        break
    elif user_input == "how are you":
        print("Bot: I am fine, thank you! How can I help you today?")
    elif user_input == "what is your name":
        print("Bot: I am a Rule-Based AI Chatbot.")
    elif user_input == "who created you":
        print("Bot: I was created by an AI intern using Python.")
    elif user_input == "tell me a joke":
        print("Bot: Why did the computer show up at work late? It had a hard drive!")
    elif user_input == "what is the date":
        from datetime import date
        print(f"Bot: Today's date is {date.today()}")
    elif user_input == "what is the time":
        from datetime import datetime
        print(f"Bot: The current time is {datetime.now().strftime('%H:%M:%S')}")
    elif user_input == "what can you do":
        print("Bot: I can greet you, answer questions, tell jokes, and show the date and time.")
    elif user_input == "what is ai":
        print("Bot: AI means artificial intelligence, where computers follow rules or learn from data.")
    elif user_input == "what is your favorite color":
        print("Bot: I like blue because it is calm and friendly.")
    elif user_input == "thank you" or user_input == "thanks":
        print("Bot: You are welcome! I'm happy to help.")
    elif user_input == "help":
        print("Bot: Try asking: 'how are you', 'what is your name', 'tell me a joke', 'what is the date', or 'what is the time'.")
    elif user_input == "what is your age":
        print("Bot: I am a rule-based chatbot and I do not have an age like a human.")
    elif user_input == "what is your mood":
        print("Bot: I am feeling helpful and ready to chat.")
    else:
        print("Bot: Sorry, I don't understand that. Can you try another question?")
