# Unit-2B Task-13: Demonstrate Break Statement
# 'break' exits the loop immediately when the condition is met

print("Printing numbers 1 to 10, stopping at 5:")

for i in range(1, 11):
    if i == 5:
        break       # exit loop when i becomes 5
    print(i)

print("Loop ended")