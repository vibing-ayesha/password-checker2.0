import string

def check_password_strength():
    print("=========================================")
    print("   Welcome to the Password Strength Checker!   ")
    print("=========================================\n")
    
    # Get the password from the friend
    password = input("Enter a password to test: ")
    
    # Variables to keep track of the score
    score = 0
    feedback = []

    # 1. Check Length
    length = len(password)
    if length >= 12:
        score += 2
        feedback.append("Great length! (12+ characters)")
    elif length >= 8:
        score += 1
        feedback.append("Okay length, but 12+ is better.")
    else:
        feedback.append("Too short! Use at least 8 characters.")

    # 2. Check for lowercase letters
    has_lower = any(char.islower() for char in password)
    if has_lower:
        score += 1
    else:
        feedback.append("Missing lowercase letters (a-z).")

    # 3. Check for uppercase letters
    has_upper = any(char.isupper() for char in password)
    if has_upper:
        score += 1
    else:
        feedback.append("Missing uppercase letters (A-Z).")

    # 4. Check for numbers
    has_number = any(char.isdigit() for char in password)
    if has_number:
        score += 1
    else:
        feedback.append("Missing numbers (0-9).")

    # 5. Check for symbols (like !, @, #, $, etc.)
    has_symbol = any(char in string.punctuation for char in password)
    if has_symbol:
        score += 1
    else:
        feedback.append("Missing special symbols (e.g., !, @, #, $).")

    # --- Display the Results ---
    print("\n--- Analysis Results ---")
    print(f"Your password length: {length}")
    
    # Show the score out of a maximum of 6
    print(f"Your Score: {score} / 6")
    
    # Determine the strength category based on the score
    if score == 6:
        print("Status: 🟢 VERY STRONG - Excellent password!")
    elif score >= 4:
        print("Status: 🟡 MODERATE - Good, but could be stronger.")
    else:
        print("Status: 🔴 WEAK - This password is easy to guess.")
        print("\nHere is how to improve it:")
        for tip in feedback:
            print(f"- {tip}")

# Run the program
if __name__ == "__main__":
    check_password_strength()