#Unit-2B_Task-7_Fibonacci_Series_N_Terms_For_Loop.py
n=int(input("Enter a Number : "))
b=1
a=0
c=0
#print(0,1)
for i in range(n):
    print(a)
    c=a+b
    a,b=b,c
    
