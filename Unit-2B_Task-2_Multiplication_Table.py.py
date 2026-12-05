#Write a python program to print the multiplication table of a number
#1. using for loop
n=int(input("ENTER A NUMBER : "))
print("using for loop")
count=1
for count in range(count,11):
    print(f"{n} x {count} = {count*n}")
#2. using while loop
print("using while loop",)
i=1
while i<=10:
    print(f"{n} x {i} = {i*n}")
    i+=1
