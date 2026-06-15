print("Welcome to ChatBot!")
print("Type 'bye' to exit.\n")

while True:
    user_input = input("You: ").lower()

    if user_input == "hello":
        print("Bot: Hello! How can I help you?")
    elif user_input == "hi":
        print("Bot: Hi! Nice to meet you.")
    elif user_input == "how are you":
        print("Bot: I am doing well. Thank you!")
    elif user_input == "what is your name":
        print("Bot: My name is ChatBot.")
    elif user_input == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break
    else:
        print("Bot: Sorry, I didn't understand that.")