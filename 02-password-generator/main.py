import random  # Standard-library module for random selection
import string  # Standard-library collections of characters
length = int(input("Password length: "))  # input() is built in; int() converts text to integer
characters = string.ascii_letters + string.digits + "!@#$%"  # Character sets from string
password = ""  # Create an empty string
for item in range(length):  # for and range are Python built-ins
    password = password + random.choice(characters)  # choice() selects one random character
print("Your password:", password)  # Built-in print() displays the result
