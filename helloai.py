print("Hello! I am an AI Bot. What is your name?")
name=input()
print(f"Hi, {name}. It's nice to meet you. How are you feeling today (good/bad)?")
mood=input()
if mood == "bad":
    print("I am sorry to hear that. Hope you feel better soon.")
elif mood == "good":
    print("That's nice to hear.")
else:
    print("I understand, moods can be hard to put into words.")

print(f"Goodbye {name}, it was nice chatting with you.")
