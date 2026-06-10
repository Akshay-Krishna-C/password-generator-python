"""
Password Generator
------------------
A simple program that creates a random, secure password.
The user can choose the length and which character types to include.
Generated passwords can be saved to a history file for later viewing.
"""

import random
import string
from datetime import datetime

# Special characters we allow in passwords (defined once so we reuse the same set)
SPECIAL_CHARACTERS = "!@#$%^&*()-_=+[]{}|;:,.<>?"

# Name of the text file where password history is stored
HISTORY_FILE = "password_history.txt"


def get_yes_no(prompt):
    """
    Ask a yes/no question and return True for yes, False for no.
    Keeps asking until the user enters a valid answer.
    """
    while True:
        answer = input(prompt).strip().lower()

        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False

        print("Please enter 'y' or 'n' (yes/no).")


def get_minimum_length(include_numbers, include_special):
    """
    Calculate the smallest allowed password length.

    We need at least one character from each enabled type:
    - uppercase and lowercase are always required (2 characters)
    - numbers add 1 if enabled
    - special characters add 1 if enabled
    """
    minimum = 2  # uppercase + lowercase

    if include_numbers:
        minimum += 1
    if include_special:
        minimum += 1

    return minimum


def get_password_length(minimum):
    """
    Ask the user for password length.
    Validates that the input is a whole number and meets the minimum.
    """
    while True:
        try:
            length = int(input(f"Enter password length (minimum {minimum}): "))

            if length < minimum:
                print(
                    f"Password must be at least {minimum} characters "
                    f"to include every selected character type. Try again."
                )
                continue

            if length > 128:
                print("Password length cannot exceed 128. Try again.")
                continue

            return length

        except ValueError:
            print("Please enter a whole number (e.g. 12).")


def build_character_pool(include_numbers, include_special):
    """
    Build a string of all characters allowed in the password,
    based on what the user chose to include.
    """
    # Uppercase and lowercase are always included
    pool = string.ascii_uppercase + string.ascii_lowercase

    if include_numbers:
        pool += string.digits

    if include_special:
        pool += SPECIAL_CHARACTERS

    return pool


def generate_password(length, include_numbers, include_special):
    """
    Generate a random password of the given length.

    Steps:
    1. Pick one character from each required type (guarantees variety)
    2. Fill the rest randomly from the full character pool
    3. Shuffle so required characters are not always at the start
    """
    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase

    # Start with one uppercase and one lowercase (always required)
    password_chars = [
        random.choice(uppercase),
        random.choice(lowercase),
    ]

    # Add one number if the user wants numbers
    if include_numbers:
        password_chars.append(random.choice(string.digits))

    # Add one special character if the user wants them
    if include_special:
        password_chars.append(random.choice(SPECIAL_CHARACTERS))

    # Fill remaining slots with random picks from the full pool
    all_chars = build_character_pool(include_numbers, include_special)
    remaining_count = length - len(password_chars)

    for _ in range(remaining_count):
        password_chars.append(random.choice(all_chars))

    # Mix the list so required characters are spread throughout
    random.shuffle(password_chars)

    return "".join(password_chars)


def assess_password_strength(password, length, include_numbers, include_special):
    """
    Rate the password as Weak, Medium, or Strong.

    Strength depends on:
    - password length
    - how many character types are included in the password
    - how many types the user allowed (we compare against their choices)
    """
    # Check which character types actually appear in the password
    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)
    has_special = any(not char.isalnum() for char in password)

    types_present = sum([has_upper, has_lower, has_digit, has_special])

    # Maximum types possible based on user settings
    max_types = 2  # uppercase + lowercase
    if include_numbers:
        max_types += 1
    if include_special:
        max_types += 1

    # Strong: long password using every type the user allowed
    if length >= 12 and types_present == max_types and max_types >= 3:
        return "Strong"

    # Medium: decent length with most allowed types included
    if length >= 8 and types_present >= max(2, max_types - 1):
        return "Medium"

    # Everything else is considered weak
    return "Weak"


def save_password_to_history(password, strength, length):
    """
    Save a generated password to the history text file.

    Uses append mode ('a') so new entries are added without
    deleting previous passwords.
    """
    # Get the current date and time in a readable format
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # 'with open(...)' automatically closes the file when done
    with open(HISTORY_FILE, "a", encoding="utf-8") as file:
        file.write(f"Date: {timestamp}\n")
        file.write(f"Length: {length}\n")
        file.write(f"Strength: {strength}\n")
        file.write(f"Password: {password}\n")
        file.write("-" * 40 + "\n")


def display_password_history():
    """
    Read the history file and show all previously saved passwords.

    Handles the case where the file does not exist yet or is empty.
    """
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            contents = file.read()

        if contents.strip() == "":
            print("\nNo passwords have been saved yet.")
            return

        print("\n=== Password History ===\n")
        print(contents)

    except FileNotFoundError:
        print("\nNo history file found yet. Generate a password first!")


def get_menu_choice():
    """
    Show the main menu and validate the user's choice.
    Returns '1', '2', or '3'.
    """
    print("Menu:")
    print("  1. Generate a new password")
    print("  2. View password history")
    print("  3. Exit")

    while True:
        choice = input("\nEnter your choice (1-3): ").strip()

        if choice in ("1", "2", "3"):
            return choice

        print("Invalid choice. Please enter 1, 2, or 3.")


def run_password_generation():
    """Handle the full password generation flow for one password."""
    print("Choose which character types to include:\n")
    include_numbers = get_yes_no("Include numbers (0-9)? (y/n): ")
    include_special = get_yes_no("Include special characters (!@#...)? (y/n): ")

    minimum_length = get_minimum_length(include_numbers, include_special)
    print()
    length = get_password_length(minimum_length)

    password = generate_password(length, include_numbers, include_special)
    strength = assess_password_strength(
        password, length, include_numbers, include_special
    )

    print(f"\nYour generated password ({length} characters):")
    print(password)
    print(f"Password strength: {strength}")

    # Save this password to the history file
    save_password_to_history(password, strength, length)
    print(f"\nPassword saved to '{HISTORY_FILE}'.")


def main():
    """Run the password generator program."""
    print("=== Password Generator ===\n")

    while True:
        choice = get_menu_choice()

        if choice == "1":
            print()
            run_password_generation()
        elif choice == "2":
            display_password_history()
        elif choice == "3":
            print("\nGoodbye!")
            break

        print()


# Run the program only when this file is executed directly
if __name__ == "__main__":
    main()
