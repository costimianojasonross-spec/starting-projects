print("Welcome to Mad Libs!")

# Ask the user for words
name = input("Enter a name: ")
place = input("Enter a place: ")
adjective = input("Enter an adjective: ")
noun = input("Enter a noun: ")
verb = input("Enter a verb: ")
animal = input("Enter an animal: ")

# Story template
story = f"""
One day, {name} went to {place}.
It was a very {adjective} day.
Suddenly, a {animal} appeared holding a {noun}.
Without thinking, {name} decided to {verb}.
And that’s how the adventure began!
"""

# Print the story
print("\nHere is your Mad Libs story:")
print(story)
