# 1. Import the random module
import random

# 2. Create subjects
subjects = [
    "Sachin Tendulkar",
    "Hrithik Roshan",
    "Juhi Chawla",
    "Angelina jolie",
    "Lionel Messi",
    "Thomas Muller",
    "Group of Gorillas",
    "Elephants of Kerala",
    "India Gate",
    "Ajanta & Ellora caves"
]

actions = [
    "launches",
    "celebrates",
    "dances with",
    "plays",
    "orders",
    "declares a winner",
    "enjoys",
    "visits"
]

places_or_things = [
    "at red fort",
    "at swimming pool",
    "at Cinema",
    "at zoo",
    "at football match",
    "at choupati beach",
    "at IPL match"
]

# Start the headline generation loop

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)

    headline = f" BREAKING NEWS: {subject} {action} {place_or_thing}"
    print("\n" + headline)

    use_input = input("\nDo you want another headline? (yes/no)").strip().lower()
    if use_input == "no":
        break

# print good bye message
print("\nThanks for using Fake News Headline Generator. Have a fun day")
