import string
import secrets

def build_charset(use_upper, use_lower, use_digits, use_symbols):
    chars = ""
    if use_upper:
        chars += string.ascii_uppercase
    if use_lower:
        chars += string.ascii_lowercase
    if use_digits:
        chars += string.digits
    if use_symbols:
        chars += "!@#$%^&*()-_=+[]{};:,.<>/?"
    return chars

def generate_password(length, charset):
    return "".join(secrets.choice(charset) for _ in range(length))

def ask_bool(prompt):
    ans = input(prompt + " (y/n): ").strip().lower()
    return ans.startswith('y')

def main():
    print("=== Simple Password Generator ===")
    while True:
        try:
            length = int(input("Enter desired password length (4-128): ").strip())
            if 4 <= length <= 128:
                break
            print("Please choose a number between 4 and 128.")
        except ValueError:
            print("Enter a valid number.")

    use_upper = ask_bool("Include UPPERCASE letters?")
    use_lower = ask_bool("Include lowercase letters?")
    use_digits = ask_bool("Include digits?")
    use_symbols = ask_bool("Include symbols like !@#$ ?")

    charset = build_charset(use_upper, use_lower, use_digits, use_symbols)
    if not charset:
        print("You must include at least one character type. Exiting.")
        return

    password = generate_password(length, charset)
    print("\nGenerated password:\n" + password)

if __name__ == "__main__":
    main()
