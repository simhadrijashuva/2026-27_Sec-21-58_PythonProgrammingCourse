#Unit-2D_Task-6_String_Formatting
n=input("enter your name : ")
a=int(input("enter your age : "))
print(f"name : {n} \n age : {a}")
print("name : {} \n age : {}".format(n,a))
print(f"name : %s \n age : %d "%(n,a))