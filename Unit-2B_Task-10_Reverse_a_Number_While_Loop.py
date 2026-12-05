# Unit-2B Task-10: Reverse a Number using While Loop

num = int(input("Enter a number: "))
original = num
rev = 0

while num > 0:
    digit = num % 10          # extract last digit
    rev = rev * 10 + digit    # build reversed number
    num = num // 10           # remove last digit

print("Original number:", original)
print("Reversed number:", rev)