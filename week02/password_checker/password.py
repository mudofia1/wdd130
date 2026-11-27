
# PASSWORD CHECKER PROJECT
# Exceeding requirements:
# This program provides personalized suggestions for improving weak
# passwords, explains password weaknesses, and gives a security rating.
# It also allows users to check multiple passwords until they choose to quit.

LOWER = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j",
    "k", "l", "m", "n", "o", "p", "q", "r", "s", "t",
    "u", "v", "w", "x", "y", "z"]

UPPER = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J",
    "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T",
    "U", "V", "W", "X", "Y", "Z"]

DIGITS = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]

SPECIAL = ["!", "@", "#", "$", "%", "^", "&", "*",
    "(", ")", "-", "_", "+", "=", "?", "."]


def word_in_file(word, filename, case_sensitive=False):
    """Check whether a word exists in a file."""

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            file_word = line.strip()

            if case_sensitive:
                if word == file_word:
                    return True
            else:
                if word.lower() == file_word.lower():
                    return True

    return False


def word_has_character(word, character_list):
    """Check whether a word contains any character in a list."""

    for character in word:
        if character in character_list:
            return True

    return False


def word_complexity(word):
    """Calculate password complexity from 0 to 4."""

    complexity = 0

    if word_has_character(word, LOWER):
        complexity += 1

    if word_has_character(word, UPPER):
        complexity += 1

    if word_has_character(word, DIGITS):
        complexity += 1

    if word_has_character(word, SPECIAL):
        complexity += 1

    return complexity


def password_strength(password, min_length=10, strong_length=16):
    """Calculate password strength from 0 to 5."""

    if word_in_file(password, "wordlist.txt"):
        return 0

    if word_in_file(password, "toppasswords.txt"):
        return 0

    if len(password) < min_length:
        return 1

    if len(password) >= strong_length:
        return 5

    return word_complexity(password) + 1


def password_tips(password):
    """Give personalized suggestions for improving a password."""

    print("\nHow to improve your password:")

    if len(password) < 10:
        print("- Make your password at least 10 characters long.")

    if not word_has_character(password, LOWER):
        print("- Add lowercase letters.")

    if not word_has_character(password, UPPER):
        print("- Add uppercase letters.")

    if not word_has_character(password, DIGITS):
        print("- Add numbers.")

    if not word_has_character(password, SPECIAL):
        print("- Add special characters such as !, @, or #.")

    if len(password) < 16:
        print("- Consider using 16 or more characters.")

    print("- Avoid dictionary words and commonly used passwords.")


def main():
    """Run the password checker until the user quits."""

    print("=" * 45)
    print("       WELCOME TO PASSWORD CHECKER")
    print("=" * 45)

    while True:
        password = input(
            "\nEnter your password (or Q to quit): "
        )

        if password.lower() == "q":
            print("Thank you for using Password Checker!")
            break

        if password == "":
            print("Please enter a password.")
            continue

        if word_in_file(password, "wordlist.txt"):
            print("Password is a dictionary word and is not secure.")
            print("Password Strength: 0/5")
            password_tips(password)
            continue

        if word_in_file(password, "toppasswords.txt"):
            print("Password is a commonly used password and is not secure.")
            print("Password Strength: 0/5")
            password_tips(password)
            continue

        strength = password_strength(password)

        print(f"\nPassword Strength: {strength}/5")

        if strength == 1:
            print("Password is too short and is not secure.")

        elif strength == 5:
            if len(password) >= 16 and word_complexity(password) < 4:
                print(
                    "Password is long, length trumps complexity "
                    "this is a good password"
                )
            else:
                print("Your password is very strong!")

        elif strength >= 3:
            print("Your password is becoming stronger.")

        else:
            print("Your password needs improvement.")

        if strength < 5:
            password_tips(password)

        else:
            print("Great job! Keep your password private.")

        print("-" * 45)


if __name__ == "__main__":
    main()
