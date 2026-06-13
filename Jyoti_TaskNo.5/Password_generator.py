import random 
import string

print("==Random Password Generator==")

length = int(input("Enter Password length : "))

letters = input("Include letters? (yes/no):  ").lower()
numbers = input("Include numbers? (yes/no):  ").lower()
symbols = input("Include symbols? (yes/no):  ").lower()

characters = ""

if letters == "yes":
    characters += string.ascii_letters

if numbers == "yes":
    characters += string.digits

if symbols == "yes":
    characters += string.punctuation

if characters == "":
    print("Please select at least one character type." )
else:
    password = ""

    for i in range(length):
        password += random.choice(characters)

    print("\nGenerated Password: ", password)
    
