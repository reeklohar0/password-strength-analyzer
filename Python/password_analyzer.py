
import re

print("=" * 45)
print("       PASSWORD STRENGTH ANALYZER")
print("=" * 45)

password = input("Enter a sample password to check: ")

score = 0
suggestions = []

# Check common weak passwords
common_passwords = [
    "password",
    "123456",
    "12345678",
    "admin",
    "qwerty",
    "password123"
]

if password.lower() in common_passwords:
    print("\nResult: VERY WEAK")
    print("Warning: This is a commonly used password.")
    print("Please choose a stronger password.")

else:
    # Check password length
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    # Check uppercase letters
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add an uppercase letter.")

    # Check lowercase letters
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add a lowercase letter.")

    # Check numbers
    if re.search(r"[0-9]", password):
        score += 1
    else:
        suggestions.append("Add a number.")

    # Check special characters
    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    else:
        suggestions.append("Add a special character.")

    # Display strength
    print("\nPassword Score:", score, "/ 5")

    if score <= 2:
        print("Password Strength: WEAK")
    elif score <= 4:
        print("Password Strength: MODERATE")
    else:
        print("Password Strength: STRONG")

    # Display suggestions
    if suggestions:
        print("\nSecurity Suggestions:")
        for suggestion in suggestions:
            print("-", suggestion)
    else:
        print("\nGood! All basic checks passed.")

print("\n" + "=" * 45)
print("       ANALYSIS COMPLETED")
print("=" * 45)
