import random
import string
print("===== RANDOM PASSWORD GENERATOR =====")
length = int(input("Enter password length (minimum 8): "))
if length < 8:
    print("Password length must be at least 8.")
else:
    print("\nChoose password characters:")
    print("1. Uppercase letters")
    print("2. Lowercase letters")
    print("3. Numbers")
    print("4. Symbols")
    choice = input("Enter your choices (example: 1234): ")
    characters = ""
    password = ""
    if "1" in choice:
        characters += string.ascii_uppercase
        password += random.choice(string.ascii_uppercase)
    if "2" in choice:
        characters += string.ascii_lowercase
        password += random.choice(string.ascii_lowercase)
    if "3" in choice:
        characters += string.digits
        password += random.choice(string.digits)
    if "4" in choice:
        characters += string.punctuation
        password += random.choice(string.punctuation)
    if len(set(choice) & set("1234")) < 2:
        print("Please select at least two character types.")
    elif len(password) > length:
        print("Password length is too short for selected types.")
    else:
        while len(password) < length:
            password += random.choice(characters)
        password = ''.join(random.sample(password, len(password)))
        print("Your generated password is:", password)
