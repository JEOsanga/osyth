conversation = []

print("⭐ Welcom to Osyth v0.1")

while True:

    user_input = input("\nYou: ")
    conversation.append("You: " + user_input)

    print()

    reply = ""
    conversation.append("Osyth: " + reply)
    print(reply)

    if user_input.lower() == "exit":
        print("Goodbye Lizzy ⭐")
        break

with open("conversations/chat.txt", "w") as file:
    for line in conversation:
        file.write(line + "\n")