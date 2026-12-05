#	Implement a Python program to remove duplicate elements from a list
l=[]
for i in range(1,6):
    n=int(input("enter a number : "))
    l.append(n)
print("YOUR LIST : {}".format(l))
l1=[]
for i in l :
    if i not in l1 :
        l1.append(i)
print("The list without duplicates : {}".format(l1))