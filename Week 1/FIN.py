while True:
    user_input = input("You: ").lower()

    if user_input == "hello":
        print("Bot: Hi there!")

    elif user_input == "how are you":
        print("Bot: I'm fine, thank you!")

    elif user_input == "bye":
        print("Bot: Goodbye!")
        break  # stops the program

    else:
        print("Bot: I don't understand.")