responses = {
    "hello": "Hi! Nice to meet you.",
    "how are you": "I am doing great!",
    "what is your name": "My name is OZE Bot.",
    "bye": "Goodbye!"
}

while True:

    message = input("You: ")

    if message == "exit":
        print("Bot: Goodbye!")
        break

    if message in responses:
        response = responses[message]
    else:
        response = "I don't understand that question."

    print("Bot:", response)

    with open("chat_history.txt", "a") as file:
        file.write("User: " + message + "\n")
        file.write("Bot: " + response + "\n")