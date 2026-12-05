#check whether the number is zero or positive or negative
n=float(input("Enter a Number: "))
if n>0:
    print(f"The number {n} is positive")
elif n<0:
    print(f"The number {n} is negative")
else:
    print(f"The number {n} is zero")