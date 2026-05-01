import re
import hashlib
import os
import random
import string

OLD_PASSWORD_FILE = "old_passwords.txt"

COMMON_PASSWORDS = [
    "password", "123456", "qwerty", "admin",
    "letmein", "welcome", "password123"
]


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def is_reused(password):
    if not os.path.exists(OLD_PASSWORD_FILE):
        return False

    with open(OLD_PASSWORD_FILE, "r") as file:
        stored_hashes = file.read().splitlines()

    return hash_password(password) in stored_hashes


def save_password(password):
    with open(OLD_PASSWORD_FILE, "a") as file:
        file.write(hash_password(password) + "\n")


def analyze_password(password):
    score = 0
    feedback = []

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Increase password length to at least 8 characters.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters.")

    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add numbers.")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Add special characters.")

    if password.lower() in COMMON_PASSWORDS:
        score = 0
        feedback.append("This is a very common/weak password.")

    if is_reused(password):
        feedback.append("Password has been used before. Choose a new one.")
        score -= 2

    if score <= 2:
        strength = "Weak"
    elif score <= 5:
        strength = "Moderate"
    else:
        strength = "Strong"

    return strength, feedback


def suggest_password():
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(random.choice(chars) for _ in range(14))


def main():
    print("=== Password Strength Analyzer ===")

    password = input("Enter password to analyze: ")

    strength, feedback = analyze_password(password)

    print(f"\nPassword Strength: {strength}")

    if feedback:
        print("\nSuggestions:")
        for item in feedback:
            print("-", item)

    if strength != "Strong":
        print("\nSuggested Strong Password:")
        print(suggest_password())

    save_password(password)


if __name__ == "__main__":
    main()