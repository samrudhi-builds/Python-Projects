import secrets
import string


def main():
    try:
        length = int(input("Password length: "))
        minimums = [
            (string.ascii_lowercase, int(input("Minimum lowercase letters: "))),
            (string.ascii_uppercase, int(input("Minimum uppercase letters: "))),
            (string.digits, int(input("Minimum digits: "))),
            (string.punctuation, int(input("Minimum special characters: "))),
        ]
    except ValueError:
        raise SystemExit("Enter whole numbers for the length and character counts.")

    if length < 1:
        raise SystemExit("Password length must be at least 1.")
    if any(count < 0 for _, count in minimums):
        raise SystemExit("Minimum character counts cannot be negative.")

    required = sum(count for _, count in minimums)
    if required > length:
        raise SystemExit("Minimum character counts exceed the password length.")

    password = []
    for alphabet, count in minimums:
        password.extend(secrets.choice(alphabet) for _ in range(count))

    all_characters = string.ascii_letters + string.digits + string.punctuation
    password.extend(secrets.choice(all_characters) for _ in range(length - required))
    secrets.SystemRandom().shuffle(password)
    print("".join(password))


if __name__ == "__main__":
    main()
