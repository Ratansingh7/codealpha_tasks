# Basic Rule-Based Chatbot

def chatbot_response(message):
    message = message.lower().strip()

    if message == "hello" or message == "hi":
        return "Hi!"
    elif message == "how are you":
        return "I'm fine, thanks!"
    elif message == "what is your name":
        return "I'm a Basic Chatbot."
    elif message == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I don't understand that."

print("=== Basic Chatbot ===")
print("Type 'bye' to exit the chatbot.")

while True:
    user_input = input("\nYou: ")

    response = chatbot_response(user_input)
    print("Bot:", response)

    if user_input.lower().strip() == "bye":
        break

print("Chat ended. Thank you!")