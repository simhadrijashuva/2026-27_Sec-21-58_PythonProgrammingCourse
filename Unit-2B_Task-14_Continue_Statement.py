# Unit-2B Task-14: Demonstrate Continue Statement
# 'continue' skips the rest of the current iteration and moves to the next one

print("Printing odd numbers from 1 to 10:")

for i in range(1, 11):
    if i % 2 == 0:
        continue    # skip even numbers
    print(i)

print("Loop ended")