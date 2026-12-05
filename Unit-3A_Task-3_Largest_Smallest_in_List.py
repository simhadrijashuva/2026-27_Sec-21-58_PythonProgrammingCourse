#Unit-3A_Task-3_Largest_Smallest_in_List.
l=[]
for i in range(1,6):
    n=int(input("enter a number : "))
    l.append(n)
print("YOUR LIST : {}".format(l))
la=0
s=l[0]
for i in l :
    if la <= i :
        la = i 

    if  s >= i:
        s=i
print(" The largest in List : {} \n The Smallest in List : {} ".format(la,s),end="")