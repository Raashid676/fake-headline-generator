# Fake Headline Generator 

import random

subjects = [
    "Shah Rukh Khan",
    "Virat Kohli",
    "PM Modi",
    "A Cat"
]

actions = [
    "launches",
    "cancels",
    "dances with",
    "eats",
    "declares war on",
    "orders",
    "celebrates"
]

places_things = [
    "at Red Fort",
    "in a Mumbai local train",
    "a plate of samosa",
    "during an IPL match",
    "at India Gate"
]

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_thing = random.choice(places_things)

    headline = f" BREAKING NEWS: {subject} {action} {place_thing}!"
    print("\n" + headline)

    user_input = input("\nDo you want another headline? (yes/no): ").strip().lower()
    if user_input == "no":
        break

print("\nThanks for using the Fake News Headline Generator. Have a fun day!")
