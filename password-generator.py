import random, string

def get_integer_input(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")

def get_yes_no_input(prompt):
    while True:
        choice = input(prompt).lower()
        if choice in ['y', 'n']:
            return choice == 'y'
        else:
            print("Invalid input. Please enter 'y' or 'n'.")

def generate_password(length, num_lowercase, num_uppercase, num_digits, num_symbols):
    password_chars = []
    char_pool = []

    if num_lowercase > 0:
        password_chars.extend(random.choice(string.ascii_lowercase) for _ in range(num_lowercase))
        char_pool.append(string.ascii_lowercase)
    if num_uppercase > 0:
        password_chars.extend(random.choice(string.ascii_uppercase) for _ in range(num_uppercase))
        char_pool.append(string.ascii_uppercase)
    if num_digits > 0:
        password_chars.extend(random.choice(string.digits) for _ in range(num_digits))
        char_pool.append(string.digits)
    if num_symbols > 0:
        password_chars.extend(random.choice(string.punctuation) for _ in range(num_symbols))
        char_pool.append(string.punctuation)

    remaining_length = length - len(password_chars)
    if remaining_length < 0:
        return "Error: The sum of character counts is greater than the total password length."

    if not char_pool:
        char_pool.extend([string.ascii_lowercase, string.ascii_uppercase, string.digits, string.punctuation])

    all_chars = "".join(char_pool)
    password_chars.extend(random.choice(all_chars) for _ in range(remaining_length))

    random.shuffle(password_chars)
    return "".join(password_chars)

if __name__ == '__main__':
    length = get_integer_input("Enter the password length: ")

    use_lowercase = get_yes_no_input("Include lowercase letters? (y/n): ")
    num_lowercase = 0
    if use_lowercase:
        num_lowercase = get_integer_input("How many lowercase letters? ")

    use_uppercase = get_yes_no_input("Include uppercase letters? (y/n): ")
    num_uppercase = 0
    if use_uppercase:
        num_uppercase = get_integer_input("How many uppercase letters? ")

    use_digits = get_yes_no_input("Include digits? (y/n): ")
    num_digits = 0
    if use_digits:
        num_digits = get_integer_input("How many digits? ")

    use_symbols = get_yes_no_input("Include symbols? (y/n): ")
    num_symbols = 0
    if use_symbols:
        num_symbols = get_integer_input("How many symbols? ")

    password = generate_password(length, num_lowercase, num_uppercase, num_digits, num_symbols)
    print("Generated password:", password)