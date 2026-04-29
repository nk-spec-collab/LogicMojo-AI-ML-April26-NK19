
"""
Create hollow square shape
        *****
        *   *
        *   *
        *   *
        *****
"""

# Size of the square
side_length = 5

# Loop through each row
for row in range(1, side_length + 1):
    
    # Loop through each column in that row
    for col in range(1, side_length + 1):
        
        if row == 1 or row == side_length or col == 1 or col == side_length:
            print('*', end='')
        else:
            print(' ', end='')
            
    # Move to the next line after finishing all columns in the row
    print()

