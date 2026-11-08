# Simple Password Generator
# 11/8/26
__author__ = "Deven Surana"

# region IMPORTS
from pick import pick
import random
# endregion

# region GLOBAL VARIABLES
options = ["Yes", "No"]
# endregion

# region HELPER FUNCTIONS
def yes_no(action):
    if action == "yes":
        return True
    elif action == "no":
        return False

def display_input(text, options):
    action = pick(options, text, indicator="=>", default_index=0, clear_screen=False)[0]
    return action.lower()

def load_file_to_list(file, list):
    f = open(file)

    for line in f:
        list.append(line.strip())

# endregion

def main():
    global options

    # region VARS/LISTS
    include_numbers = None
    include_special_chars = None
    include_uppercase = None
    easy_remember = None

    special_char_amount = 0
    uppercase_amount = 0
    number_amount = 0
    regular_amount = 0
    total = random.randint(10, 26)

    numbers = []
    special_chars = []
    letters = []
    selected_chars = []

    password = ""
    # endregion

    print("Welcome to Password Generator!")
    print("The first step will be to answer some questions about what symbols you want in your password, then we will generate it!")
    input("Press enter to continue...")

    # region PASSWORD RULE INPUT
    include_numbers = yes_no(display_input("Do you want to use numbers? ", options))
    if include_numbers:
        print("Numbers will be included in your password.")
    else:
        print("You will not have any numbers in your password.")

    include_special_chars = yes_no(display_input("Do you want to include special characters? ", options))
    if include_special_chars:
        print("Special characters will be included in your password.")
    else:
        print("You will not have any special characters in your password.")

    include_uppercase = yes_no(display_input("Do you want to include uppercase letters? ", options))
    if include_uppercase:
        print("Uppercase letters will be included in your password.")
    else:
        print("You will not have any uppercase letters in your password.")

    easy_remember = display_input("Do you want to have an easy to remember password (words, not random letters)? ", options)
    if easy_remember:
        print("Your password will be easy to remember with words as the building blocks.")
    else:
        print("Your password will be completely random letters.")



    # endregion

    # region FIND CHAR AMOUNTS AND LOAD CHARS
    if easy_remember:
        load_file_to_list("oxford_5000.txt", letters)
        if not include_uppercase:
            letters = [item.lower() for item in letters]
    else:
        load_file_to_list("letters.txt", letters)
        if include_uppercase:
            uppercase_amount = random.randint(1, 6)
    if include_numbers:
        numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
        number_amount = random.randint(1, 4)
    if include_special_chars:
        load_file_to_list("special_chars.txt", special_chars)
        special_char_amount = random.randint(1, 4)

    regular_amount = total - (uppercase_amount + special_char_amount + number_amount)
    if easy_remember:
        regular_amount = random.randint(1, 4)
    # endregion

    # region PICK RANDOM CHARACTERS
    for _ in range(regular_amount):
        selected_chars.append(random.choice(letters))
    for _ in range(number_amount):
        selected_chars.append(random.choice(numbers))
    for _ in range(special_char_amount):
        selected_chars.append(random.choice(special_chars))
    for _ in range(uppercase_amount):
        selected_chars.append(random.choice(letters).upper())
    # endregion

    # region ASSEMBLE PASSWORD
    for _ in range(len(selected_chars)):
        tmp = random.choice(selected_chars)
        password += str(tmp)
        selected_chars.remove(tmp)
    # endregion

    print("\nYour password is:", password)

if __name__ == "__main__":
    main()