#Write a python program to print numbers from 1 to N
#1. using for loop
n=int(input("ENTER A NUMBER : "))
start=1
for i in range(start,n+1):
    print(i)

#2. using while loop
count=1
while count<n+1:
    print(count)
    count+=1
print("LOOP END")
