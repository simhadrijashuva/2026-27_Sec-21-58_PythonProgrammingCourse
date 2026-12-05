#Implement a Python program to remove duplicates from a list using sets
l=[]
for i in range(1,6):
    n=int(input("Enter a number : "))
    l.append(n)
print(f"liST : {l}")
s=set(l)
print(f" without dipplicates : {s}")