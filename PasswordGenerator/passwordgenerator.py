import random
import string

characters = string.ascii_letters + string.digits + string.punctuation

count = int(input("How many passwords? "))
length = int(input("Password length: "))

for i in range(count):

    password = ''.join(
        random.choice(characters)
        for j in range(length)
    )

    print(f"Password {i+1}: {password}")