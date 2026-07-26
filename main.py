import random
import string

print("=" * 50)
print("          PASSWORD GENERATOR")
print("=" * 50)

# Get password length from user
while True:
    try:
        length = int(input("Enter password length (minimum 8): "))

        if length < 8:
            print("Password length must be at least 8.\n")
        else:
            break

    except ValueError:
        print("Please enter a valid number.\n")

# Character sets
lowercase = string.ascii_lowercase
uppercase = string.ascii_uppercase
numbers = string.digits
symbols = string.punctuation

# Combine all characters
all_characters = lowercase + uppercase + numbers + symbols

# Generate password
password = ""

for i in range(length):
    password += random.choice(all_characters)

# Display result
print("\n" + "=" * 50)
print("Generated Password:")
print(password)
print("=" * 50)