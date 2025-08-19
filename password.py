import random
import string

def generate_password(length):
    if length < 4:
        return "Password length should be at least 4 characters."
    letters = string.ascii_letters  
    digits = string.digits          
    symbols = string.punctuation    
    all_chars = letters + digits + symbols
    password = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(digits),
        random.choice(symbols)
    ]
    password += random.choices(all_chars, k=length - 4)
    random.shuffle(password)

    return ''.join(password)

try:
    user_length = int(input("Enter desired password length: "))
    password = generate_password(user_length)
    print(f"\nGenerated Password: {password}")
except ValueError:
    print("Please enter a valid number.")