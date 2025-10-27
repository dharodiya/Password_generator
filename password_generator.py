import random
import string

# Define the characters to use in the password
all_characters = string.ascii_letters + string.digits + string.punctuation

def generate_password(length):
    password = ''.join(random.choice(all_characters) for _ in range(length))
    return password

if __name__ == "__main__":
    print("Welcome to the Password Generator!")
    try:
        length = int(input("Enter the desired password length (e.g., 8-20): "))
        if length < 1:
            print("Password length must be at least 1.")
        else:
            password = generate_password(length)
            print(f"Your generated password is: {password}")
    except ValueError:
        print("Please enter a valid number for the length.")
