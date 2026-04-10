def chatbot():
    print("Chatbot: Hi! I'm your simple chatbot. Type 'bye' to end the conversation.")

    while True:
        user_input = input("You: ").lower()

        if user_input == 'bye':
            print("Chatbot: Goodbye! Have a great day!")
            break

        elif "hello" in user_input or "hi" in user_input:
            print("Chatbot: Hello! How can I assist you today?")
        
        elif "how are you" in user_input:
            print("Chatbot: I'm just a computer program, but I'm doing great! How can I help you?")

        elif "your name" in user_input:
            print("Chatbot: I'm a simple chatbot. You can call me whatever you like!")

        elif "help" in user_input:
            print("Chatbot: I'm here to help! Ask me anything.")

        else:
            print("Chatbot: Sorry, I didn't understand that.")

# call function OUTSIDE
chatbot()