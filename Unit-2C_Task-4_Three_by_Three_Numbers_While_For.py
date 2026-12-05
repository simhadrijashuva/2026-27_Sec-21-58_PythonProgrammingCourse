number = 1
row_loop_var = 1

while row_loop_var <= 3:
    for column_loop_var in range(1, 4):
        print(number, end=" ")
        number += 1
    print()
    row_loop_var += 1
