#Implement a Python program to demonstrate set membership testing and methods (add, remove, discard)
s=set({})
for i in range(1,6):
    n=int(input("Enter a number : "))
    s.add(n) #add
print(s) 
r=s.remove(n)
print(f"removing {n} : {s}")#removing
d=s.discard(1)
print(f"discarding 1 : {s}")