import re

def check_password(password):
    if len(password) < 8:
        return "Too short! Use at least 8 characters."
    elif not re.search(r'[A-Z]', password):
        return "Add UPPERCASE letters."
    elif not re.search(r'[a-z]', password):
        return "Add lowercase letters."
    elif not re.search(r'[0-9]', password):
        return "Add numbers (e.g., 1, 2, 3)."
    elif not re.search(r'[!@#$%^&*()]', password):
        return "Add symbols (!, @, #, etc.)."
    else:
        return "Strong password!"

password = input("Enter a password: ")
print(check_password(password))

