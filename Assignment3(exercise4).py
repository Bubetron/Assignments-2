# Exercise 4 - Password and Username Validator

def validate_credentials(username, password):
    result = {
        "username_valid": True,
        "password_valid": True,
        "errors": []
    }

    if len(username) < 6:
        result["username_valid"] = False
        result["errors"].append("Username must be at least 6 characters long.")

    if " " in username:
        result["username_valid"] = False
        result["errors"].append("Username must not contain space.")

    if len(username) == 0:
        result["username_valid"] = False
        result["errors"].append("Username cannot be empty.")
    else:
        if username[0].isalpha() == False:
            result["username_valid"] = False
            result["errors"].append("Username must start with a letter.")

    uppercase_count = 0
    lowercase_count = 0
    digit_count = 0
    special_count = 0

    special_characters = "!@#$%^&*"

    for character in password:
        if character.isupper():
            uppercase_count = uppercase_count + 1
        elif character.islower():
            lowercase_count = lowercase_count + 1
        elif character.isdigit():
            digit_count = digit_count + 1
        else:
            if character in special_characters:
                special_count = special_count + 1

    if len(password) < 8:
        result["password_valid"] = False
        result["errors"].append("Password must be at least 8 characters long.")

    if uppercase_count == 0:
        result["password_valid"] = False
        result["errors"].append("Password must contain uppercase letter.")

    if lowercase_count == 0:
        result["password_valid"] = False
        result["errors"].append("Password must contain lowercase letter.")

    if digit_count == 0:
        result["password_valid"] = False
        result["errors"].append("Password must contain a number.")

    if special_count == 0:
        result["password_valid"] = False
        result["errors"].append("Password must contain special character.")

    return result


def generate_suggestions(password):
    suggestions = []

    if len(password) < 8:
        suggestions.append("Make your password longer.")

    has_number = False
    has_special = False

    for character in password:
        if character.isdigit():
            has_number = True

        if character in "!@#$%^&*":
            has_special = True

    if has_number == False:
        suggestions.append("Add at least one number.")

    if has_special == False:
        suggestions.append("Add a special character like @ or #.")

    if len(suggestions) == 0:
        suggestions.append("Password is okay.")

    return suggestions


test_cases = [
    ("emmanuel", "Password1@"),
    ("emma", "pass"),
    ("emma nuel", "Password1@"),
    ("123emma", "Password1@"),
    ("faith12", "password"),
    ("student", "Student2026@")
]

for test in test_cases:
    username = test[0]
    password = test[1]

    print()
    print("Username:", username)
    print("Password:", password)

    result = validate_credentials(username, password)

    if result["username_valid"] == True and result["password_valid"] == True:
        print("Result: Valid")
    else:
        print("Result: Invalid")

        for error in result["errors"]:
            print(error)

    tips = generate_suggestions(password)

    print("Suggestions:")
    for tip in tips:
        print(tip)