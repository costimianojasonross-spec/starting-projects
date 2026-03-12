import string


def check_password(password):
    has_upper = False
    has_lower = False
    has_number = False
    has_special = False

    for char in password:
        if char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True
        elif char.isdigit():
            has_number = True
        elif char in string.punctuation:
            has_special = True

    if len(password) < 8:
        return "Password must be at least 8 characters long."

    if not has_upper:
        return "Password must contain at least one uppercase letter."
    if not has_lower:
        return "Password must contain at least one lowercase letter."
    if not has_number:
        return "Password must contain at least one number."
    if not has_special:
        return "Password must contain at least one special character."

    return "Password is strong."


# Test the checker
password = input("Enter a password to check: ")
result = check_password(password)
print(result)
