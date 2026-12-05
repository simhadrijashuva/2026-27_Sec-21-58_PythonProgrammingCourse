#Largest_in_Series_of_N_Numbers_For_Loop
total=int(input("Enter a total Numbers : "))
l=[]
for i in range(total):
    n=int(input(f"Enter a Number {i+1} : "))
    l.append(n)
lar=l[0]
for i in range(total):
    if lar<=l[i]:
        lar=l[i]

print(f"Largest in Series is : {lar}")

