def reverse_number(number):
    remaining = abs(number)
    reversed_number = 0
    while remaining > 0:
        remaining, digit = divmod(remaining, 10)
        reversed_number = reversed_number * 10 + digit

    return -reversed_number if number < 0 else reversed_number


def main():
    try:
        number = int(input("Enter a whole number: "))
    except ValueError:
        raise SystemExit("Enter a whole number, such as 120 or -120.")

    print(f"Original number: {number}")
    print(f"Reversed number: {reverse_number(number)}")


if __name__ == "__main__":
    main()
