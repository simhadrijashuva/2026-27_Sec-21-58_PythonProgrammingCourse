#Unit-2B_Task-6_Prime_Number_Check_For_Loop.py
n=int(input("Enter a number : "))
count=0
for i in range(2,n-1):
    if n % i == 0:
        count+=1
if count==0:
    print(f"Prime Number : {n}")
else:
    print("Not Prime Number")