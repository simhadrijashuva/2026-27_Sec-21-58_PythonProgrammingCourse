#Implement a Python program to swap two variables using tuple unpacking
a=int(input("Enter number : "))
b=int(input("Enter number : "))
a,b=b,a
print("Swaped numbers : {}, {}".format(a,b))