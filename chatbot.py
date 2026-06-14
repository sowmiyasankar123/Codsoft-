import random
from datetime import datetime
from responses import responses


print("=" * 50)
print(" SMARTBOT - RULE BASED CHATBOT")
print("=" * 50)

name = input("Enter your name: ")

print(f"\n Welcome, {name}!")
print("I am SmartBot.")
print("Type 'help' to see available commands.")
print("Type 'bye' to exit.\n")

while True:

    user = input(f"{name}: ").strip().lower()

   
    if user in ["hello", "hi", "hey", "good morning", "good evening"]:
        print("Bot:", random.choice(responses["greeting"]))

    
    elif user in ["what is your name", "who are you", "who created you"]:
        print("Bot:", random.choice(responses["about_bot"]))

    
    elif user in ["help", "show commands", "available options"]:
        print("\n Available Commands")
        print("- hello")
        print("- hi")
        print("- what is your name")
        print("- who are you")
        print("- time")
        print("- date")
        print("- thanks")
        print("- bye\n")

  
    elif user in ["time", "current time", "what time is it"]:
        current_time = datetime.now().strftime("%I:%M %p")
        print(f"Bot: Current time is {current_time}")

    elif user in ["date", "today's date", "current date"]:
        current_date = datetime.now().strftime("%d-%m-%Y")
        print(f"Bot: Today's date is {current_date}")

    
    elif user in ["thank you", "thanks"]:
        print("Bot:", random.choice(responses["thanks"]))

    
    elif user in ["bye", "goodbye", "exit"]:
        print("Bot:", random.choice(responses["bye"]))
        print(f" Goodbye, {name}!")
        break

    
    else:
        print("Bot:  Sorry, I don't understand that question.")