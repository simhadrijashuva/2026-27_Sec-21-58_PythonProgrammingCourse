# Unit-2B Task-11: Check Armstrong Number using While Loop
# An Armstrong number equals the sum of its own digits each raised to the power of the number of digits

num = int(input("Enter a number: "))
temp = num
order = len(str(num))          # number of digits
sum_of_powers = 0

while temp > 0:
    digit = temp % 10
    sum_of_powers += digit ** order
    temp //= 10

if num == sum_of_powers:
    print(num, "is an Armstrong number")
else:
    print(num, "is not an Armstrong number")