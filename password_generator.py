# Simple Password Generator
# 11/8/26
__author__ = "Deven Surana"

# Steps:
# get creation rules from user
# load relevant characters
# randomly create password

# region IMPORTS
from pick import pick
# endregion

# region GLOBAL VARIABLES
options = ["yes", "no"]
# endregion

# region HELPER FUNCTIONS
def yes_no(action):
    if action == "yes":
        return True
    elif action == "no":
        return False

def display_input(text, options):
    action = pick(options, text, indicator="=>", default_index=0, clear_screen=False)[0]
    return action

# endregion

def main():
    global options

    include_numbers = None
    include_uppercase = None
    include_special_chars = None

    # region PASSWORD RULE INPUT
    include_numbers = yes_no(display_input("Do you want to use numbers? ", options))
    if include_numbers:
        print("Numbers will be included in your password.")
    else:
        print("You will not have any numbers in your password.")

    include_uppercase = yes_no(display_input("Do you want to include uppercase letters? ", options))
    if include_uppercase:
        print("Uppercase letters will be included in your password.")
    else:
        print("You will not have any uppercase letters in your password.")

    include_special_chars = yes_no(display_input("Do you want to include special characters? ", options))
    if include_special_chars:
        print("Special characters will be included in your password.")
    else:
        print("You will not have any special characters in your password.")
    # endregion

    print("Numbers:", include_numbers)
    print("Uppercase:", include_uppercase)
    print("Special characters:", include_special_chars)

if __name__ == "__main__":
    main()