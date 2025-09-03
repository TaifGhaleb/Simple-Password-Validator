import re

password_passwords = input("Enter your Password or Passwords:")  # Asking the user to enter their password
password_passwords = password_passwords.split(",")  # To accept password separated by comma

correct_pass = []  # Creating a list
for p in password_passwords:  # Creating the loop to check the password criteria

    if len(p) <= 12 or len(p) >= 25:  # The password min and max length
        continue

    elif not re.search("([a-z])+", p):  # Searching for small letters
        continue

    elif not re.search("([A-Z])+", p):  # Searching for capital letters
        continue

    elif not re.search("([0-9])+", p):  # Searching fo numbers
        continue

    elif not re.search("([!@$%^&])+", p):  # Searching for characters
        continue

    elif not re.search("([@gmail.com])+", p):  # Searching for the suffix
        continue

    else:
        correct_pass.append(p)  # Adding the correct password to the list

print((" ").join(correct_pass))  # Printing the correct password





