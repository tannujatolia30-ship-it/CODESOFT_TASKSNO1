print("Hello! I am a simple chatbot. You can ask me about greetings or my name.Type 'bye' to exit.")
while True:
    user_input = input("You:").lower()
    if user_input =="bye":
        print("Chatbot: Goodbye! Have a nice day!")
        break
    elif "hi" in user_input or "hello" in user_input:
        print("Chatbot:Hello! How can I help you?")
    elif "your name" in user_input:
        print("Chatbot: I'm Fine! Thanks for asking ")
    elif "help" in user_input:
        print("Chatbot: You can ask me about greetings,my name,or say bye to exit.")
    elif "time" in user_input:
        import datetime
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print("Chatbot: Current time is",current_time)
    else:
        print("Chatbot: Sorry I don't understand that.")   