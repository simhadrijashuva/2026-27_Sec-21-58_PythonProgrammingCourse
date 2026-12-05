#Implement a Python program to count the frequency of each character in a string
s=input("enter a string : ")
d={}
for i in s : 
    if i in d :
      d[i]+=1
    else:
        d[i]=1
for i in d:
   print(i,":",d[i])

