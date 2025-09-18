#####################################################
# interface for the Riddler, a riddle guessing game
# ----------
# it's up to you to finish it!
# feel free to customize it as you please.
######################################################

# Imports a list of Riddle objects from riddle_list.py
from riddle_list import list_of_riddles
import random
from colorama import Fore, Back, Style

# helper function to filter riddles by difficulty
def filter_by_difficulty(user_input):
    filtered_riddles = []
    for i in range (len(list_of_riddles)):
        if (list_of_riddles[i].difficulty == user_input):
            filtered_riddles.append(list_of_riddles[i])
    return filtered_riddles

# print welcome banner
print("-"*35)
print("---- Welcome to the Riddler ----")
print("-"*35,"\n")

# initialize counter & score
i = 1
score = 0

# take user input for difficulty
difficulty = input(Fore.RED + "We have easy, medium, and hard difficulty settings. Which one would you like? ").lower()
filtered_riddles = filter_by_difficulty(difficulty)

# take user input on number of riddles they want to solve
print(Fore.BLUE + f"Great! We have a total of {len(filtered_riddles)} {difficulty}-level riddles. ")
num_of_riddles = int(input(Fore.BLUE + "How many riddles do you want to solve? "))
if num_of_riddles > len(filtered_riddles):
    num_of_riddles = len(filtered_riddles)

# get a random sample of riddles 
randomized_riddles = random.sample(filtered_riddles, k=num_of_riddles)

print(Style.RESET_ALL)

# 💻 YOUR CODE GOES BELOW HERE 💻 #
for riddle in randomized_riddles:
    # print riddle
    print("Riddle", i, ":", riddle.prompt)

    # take user's guess
    guess = input("Guess: ")

    # print result
    if riddle.check_guess(guess) == True:
        print("Correct :)")
        score += 1
    else:
        print("Incorrect :(")
    print()

    i += 1 # increment counter

print(Fore.RED + f"Score: {score}/{num_of_riddles}")