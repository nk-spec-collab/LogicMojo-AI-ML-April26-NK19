"""
Returns number of vowel characters present in the user input
"""

# User input
user_input = str(input("Enter a word/phrase: ")).strip()

# Variable initiation
vowels_list = []
vowels = "AEIOUaeiou"
count = 0

try:
    # Validation check
    if not user_input:
        raise ValueError("Input cannot be empty")

    # Logic
    for letters in user_input:
        if letters in vowels:
            vowels_list.append(letters)
            count+=1
    print(f"The number of vowels present in the given input is {count}")

except ValueError as exc:
    print(f"Input Entry Error: {exc}") # output - Input Entry Error: Input cannot be empty.
except Exception as exc:
    print(f"System Error: {exc}")