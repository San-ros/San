import random
import string

def generate_password(length, use_digits=True, use_symbols=True):
    characters = string.ascii_letters

    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    password = ''.join(random.choice(characters) for _ in range(length))
    return password


def main():
    print("Password Generator")

    try:
        length = int(input("Enter password length: "))

        digits = input("Include numbers? (y/n): ").lower() == 'y'
        symbols = input("Include symbols? (y/n): ").lower() == 'y'

        password = generate_password(length, digits, symbols)

        print("\nGenerated Password:", password)

    except ValueError:
        print("Please enter a valid number")


if __name__ == "__main__":
    main()
