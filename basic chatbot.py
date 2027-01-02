# Basic Chatbot - Responds to simple user messages
def chatbot():
    print("Chatbot: Hello! Welcome.")

    while True:
        user = input("You: ").lower().strip()

        if user in ["hello", "hi", "hey"]:
            print("Chatbot: Hi!")
        elif user in ["how are you", "how are you?"]:
            print("Chatbot: I'm fine, thanks!")
        elif user in ["bye", "goodbye"]:
            print("Chatbot: Goodbye!")
            break
        else:
            print("Chatbot: Sorry, I don't understand.")

chatbot()