"""
Validate user input
Returns reverse string
"""

# User input
user_input = input("Enter a word/phrase: ").strip()

try:
    # Validation check
    if not user_input:
        raise ValueError("Input cannot be empty")
    
    if user_input.isdigit():
        raise TypeError("Input must be text, not numbers.")

    # Logic
    reverse_output = user_input[::-1]

    print(f" The reverse string for {user_input} is {reverse_output}")

except ValueError as exc:
    print(f"Input Entry Error: {exc}") # output - Input Entry Error: Input cannot be empty
except TypeError as exc:
    print(f"Datatype Error: {exc}")  # output - Datatype Error: Input must be text, not numbers.
except Exception as exc:
    print(f"System Error: {exc}")