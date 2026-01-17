import random
import string

# Ask user for password length
length = int(input("Enter password length: "))

# Define character sets
lowercase = string.ascii_lowercase
uppercase = string.ascii_uppercase
digits = string.digits

# Combine all characters
all_characters = lowercase + uppercase + digits

# Generate password
password_list = random.sample(all_characters, length)

# Shuffle password characters
random.shuffle(password_list)

# Convert list to string
password = ''.join(password_list)

# Display password
print("Generated Password:", password)
