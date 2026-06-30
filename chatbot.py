from datetime import datetime

print("=" * 50)
print("🤖 Welcome to PyBot Chatbot")
print("Type 'bye' anytime to exit.")
print("=" * 50)

while True:
    user = input("\nYou: ").strip().lower()

    if user in ["hi", "hello", "hey"]:
        print("PyBot: Hello! Nice to meet you.")

    elif "how are you" in user:
        print("PyBot: I'm doing great! Thanks for asking. How are you?")

    elif "your name" in user or "name" in user:
        print("PyBot: My name is PyBot. I'm your Python chatbot.")

    elif "time" in user:
        current_time = datetime.now().strftime("%I:%M:%S %p")
        print(f"PyBot: The current time is {current_time}.")

    elif "date" in user:
        current_date = datetime.now().strftime("%d-%m-%Y")
        print(f"PyBot: Today's date is {current_date}.")

    elif "thanks" in user or "thank you" in user:
        print("PyBot: You're welcome! 😊")

    elif "help" in user:
        print("PyBot: I can answer simple questions about my name, time, date, and greetings.")

    elif user == "bye":
        print("PyBot: Goodbye! Have a wonderful day. 👋")
        break

    else:
        print("PyBot: Sorry, I didn't understand that. Please try asking something else.")