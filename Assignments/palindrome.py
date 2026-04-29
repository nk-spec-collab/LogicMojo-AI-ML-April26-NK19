"""
Checks if the user input is a palindrome or not.
Retry logic is present
"""

while True:
    # User input
    user_input = input("Enter a word/phrase/number: ")

    # Normalization and logic
    normalized_text = user_input.lower()

    # Checks for data presence
    if not user_input.strip():
        print("Error: Input is empty.")

    # Checks if the user input is a number
    elif user_input.isdigit():
        if user_input == user_input[::-1]:
            print(f"{user_input} is a numeric palindrome!")
        else:
            print(f"{user_input} is not a numeric palindrome.")

    # Checks if the user input string is a palindrome (Case sensitive)
    elif user_input == user_input[::-1]:
        print(f"{user_input} is a perfect case-sensitive palindrome!")
    
    # Checks if the user input string is a palindrome (Ignored case)
    elif normalized_text == normalized_text[::-1]:
        print(f"{user_input} is a palindrome (ignored case)!")

    # If all the above mentioned cases fails
    else:
        print(f"{user_input} is not a palindrome.")

    # User retry logic - Instead of running the file again and again
    while True:
        choice = input("\nDo you want to try again? (Y/N): ").strip().lower()
        
        if choice == 'y':
            # Breaks 0the Inner loop to return to the start of the outer loop
            break 
        elif choice == 'n':
            print("\nPalindrome check stopped. Run the file again to restart!")
            exit()
        else:
            # Stay in the inner loop and ask again
            print("Invalid input! Please enter only 'Y' or 'N'.")




# Using function

# def check_palindrome():
#     """Checks if the user input is a palindrome or not."""

#     # User Input
#     user_input = input("Enter a word or phrase: ")

#     # Normalization and process logic
#     normalized_text = user_input.lower()

#     if not user_input.strip():
#         print("Error: Input is empty.")
#     elif user_input.isdigit():
#         if user_input == user_input[::-1]:
#             print(f"{user_input} is a numeric palindrome!")
#         else:
#             print(f"{user_input} is not a numeric palindrome.")
#     elif user_input == user_input[::-1]:
#         print(f"{user_input} is a perfect case-sensitive palindrome!")
#     elif normalized_text == normalized_text[::-1]:
#         print(f"{user_input} is a palindrome (ignored case)!")
#     else:
#         print(f"{user_input} is not a palindrome.")

#     # User retry logic
#     def ask_to_retry():
#             choice = input("\nDo you want to try again? (Y/N): ").strip().lower()
            
#             if choice == 'y':
#                 check_palindrome() # Restart from first
#             elif choice == 'n':
#                 print("\nPalindrome check stopped. Run the file again to restart!")
#             else:
#                 print("Invalid input! Please enter only 'Y' or 'N'.")
#                 ask_to_retry() # Invalid input asks again

#     ask_to_retry()

# # Start the program for the first time
# check_palindrome()