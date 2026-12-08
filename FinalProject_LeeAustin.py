# Austin Lee
# 11/10/2026
# Final Project
# Making a game for the final project
# https://docs.google.com/document/d/1hfO8Fc9eYsq8bMrdjhmIb7s_8a24w6gR_dcrJlnLc8o/edit?usp=sharing
# treasure chest opening game with different characters to choose from that can impact your performance within the game.

import random

# CHARACTER DATA
characters = {
    "1": {
        "name": "Enforcer",
        "luck": 10,
        "armor": 90,
        "magic": 20,
        "health": 100
    },
    "2": {
        "name": "Robber",
        "luck": 80,
        "armor": 40,
        "magic": 30,
        "health": 100
    },
    "3": {
        "name": "Chemist",
        "luck": 60,
        "armor": 20,
        "magic": 90,
        "health": 100,
        "chemsuit": 100
    },
    "4": {
        "name": "Freelancer",
        "luck": 65,
        "armor": 65,
        "magic": 40,
        "health": 100
    }
}

# TREASURE CHESTS
safes = [
    ("Lockbox", 50, 100),
    ("Strongbox", 300, 550),
    ("Security Safe", 700, 1000),
    ("Bank Vault", 5000, 10000)
]

# Program Start
def main():
        
    # CHARACTER SELECTION
    print("================================")
    print("     Safe Escape")
    print("================================")

    print("Choose your character:")

    for key, character in characters.items():
        print(f"{key}. {character['name']}")

    choice = input("\nEnter your choice (1-4): ")

    while choice not in characters:
        print("Invalid choice!")
        choice = input("Choose a character (1-4): ")

    player = characters[choice]

    print(f"\nYou selected {player['name']}!")

    # DISPLAY CHARACTER STATS
    print("\nYour Stats:")
    print("Luck:", player["luck"])
    print("armor:", player["armor"])
    print("Magic:", player["magic"])
    print("Health:", player["health"])

    if "chemsuit" in player:
        print("Chemsuit:", player["chemsuit"])

    # GAME VARIABLES
    cash = 0
    safes_opened = 0

    # GAME LOOP
    while safes_opened < 10:

        print("\n==============================")
        print("you find a Random Safe")
        print("==============================")

        print("1. Open the safe")
        print("2. Skip the safe")
        print("3. View your stats")
        print("4. Quit game")

        action = input("\nWhat would you like to do? ")

        if action == "1":

            # Select random chest
            safe = random.choice(safes) # this is a list, so it gives us one safe
            # get name, min, max from the safe
            safe_name = safe[0]
            min_cash = safe[1]
            max_cash = safe[2]

            print(f"You found a {safe_name}!")
            # Maybe add a call to open_safe ONLY if the safe is trapped 
            # because that function handles how your class avoids traps.
            clean_open = open_safe(player)
            # TODO: open question: do we take away loot if the trap goes off?
            reward = random.randint(min_cash, max_cash) # default if the trap fires
            if (clean_open == True):
                # Character performance bonus
                ...
            else:
                bonus = 0
                bonus = player["luck"] / 100

                if player["name"] == "Enforcer":
                    bonus += player["armor"] / 500

                elif player["name"] == "Chemist":
                    bonus += player["magic"] / 500

                elif player["name"] == "Robber":
                    bonus += player["luck"] / 200

                elif player["name"] == "Freelancer":
                    bonus += player["armor"] / 500

                # Calculate treasure reward
                reward = random.randint(min_cash, max_cash)
            # else: trap fired, no bonus just the base cash

            cash += reward
            safes_opened += 1

            # HEALTH CHECK
            if player["health"] <= 0:
                print("\nYou have run out of health!")
                print("GAME OVER!")
                break

            if "chemsuit" in player and player["chemsuit"] <= 0:
              print("\nYour chemsuit has been ruined!")

            print("\nCongratulations!")
            print(f"You earned {reward} dollars!")

        elif action == "2":
            print("You skipped the safe.")
            safes_opened += 1

        elif action == "3":
            print("\nPLAYER STATS")
            print("Character:", player["name"])
            print("Cash:", cash)
            print("Safes opened:", safes_opened)

        elif action == "4":
            print("\nThanks for playing!")
            break

        else:
            print("Invalid option!")
            continue

        if safes_opened == 10:
            print("\nYou opened all 10 safes!")
    # FINAL SCORE
    print("\n==============================")
    print("         GAME OVER")
    print("==============================")
    print("Character:", player["name"])
    print("Total Cash:", cash)
    print("Safes Opened:", safes_opened)
    print("==============================")

def open_safe(player):
    character = player["name"]
    """
    pass in the class name
    returns: True if opened without hitting the trap, False if the trap goes off
    """
    characters = {"Enforcer": 10, "Robber": 40, "Chemist": 20, "Freelancer": 30}

    detection_chance = characters[character]

    if random.randint(1, 100) <= detection_chance:
        print(character, "detected the trap!")
        return True

    if random.randint(1, 100) <= 50:
        print(character, "triggered a trap!")
        if character == "Robber":
            print("You disarm the security alarm.")
            print("You safely collect the cash.")

        elif character == "Chemist":
            print("You geiger counter detects fissile material.")
            print("the alarm activates, releasing a poisonous gas.")
            print("you are protected from the gas with your chem suit.")
            player["chemsuit"] -= 25
            if player["chemsuit"] <= 0:
                player["chemsuit"] = 0
            print("Your protection is now", player["chemsuit"], "%")
            if player["chemsuit"] <= 0:
                player["health"] -= 25
            print("Your health is now", player["health"], "%")


        elif character == "Enforcer":
            print("You force the safe open!")
            print("The alarm activates and gunshot goes off.")
            print("you got hit but your body armor protects you.")
            player["health"] -= 10
            print("Your health is now", player["health"], "%")

        else:
            print("You open the safe...")
            print("the alarm goes off and a gunshot goes off.")
            player["health"] -= 25
            print("Your health is now", player["health"], "%")
        return False
    else:
        print(character, "opened the safe successfully!")
        return True

    # end of open_safe function




# Start the game by calling main()
if (__name__ == "__main__"):
    main() # only start the game if we run it, not off an import