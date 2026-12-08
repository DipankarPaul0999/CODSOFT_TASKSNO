import random
import string

def generate_password():
    print("--- Strong Password Generator ---")
    
    while True:
        try:
            length = int(input("\nEnter the desired password length (minimum 4): "))
            if length < 4:
                print("Please enter a length of at least 4 characters.")
                continue
            break
        except ValueError:
            print("Invalid input! Please enter a valid number.")

    print("\nSelect Complexity Level:")
    print("1. Letters only (Upper & Lowercase)")
    print("2. Letters + Numbers")
    print("3. Letters + Numbers + Special Characters (Recommended)")
    
    complexity = input("Enter choice (1/2/3): ").strip()

    if complexity == '1':
        characters = string.ascii_letters
    elif complexity == '2':
        characters = string.ascii_letters + string.digits
    else:
        characters = string.ascii_letters + string.digits + string.punctuation

    password = ''.join(random.choice(characters) for _ in range(length))
    print(f"\nGenerated Password: {password}")

if __name__ == "__main__":
    generate_password()