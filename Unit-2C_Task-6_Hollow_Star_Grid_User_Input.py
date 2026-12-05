# First version: 5 x 5 hollow grid.
rows = 5

for row_loop_var in range(1, rows + 1):
    for column_loop_var in range(1, rows + 1):
        if (row_loop_var == 1 or row_loop_var == rows or
                column_loop_var == 1 or column_loop_var == rows):
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

# Generalized version: size entered by the user.
rows = int(input("Enter grid size (rows and columns): "))

for row_loop_var in range(1, rows + 1):
    for column_loop_var in range(1, rows + 1):
        if (row_loop_var == 1 or row_loop_var == rows or
                column_loop_var == 1 or column_loop_var == rows):
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()
