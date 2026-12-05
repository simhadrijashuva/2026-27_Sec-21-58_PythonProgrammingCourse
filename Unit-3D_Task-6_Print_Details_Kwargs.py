#Unit-3D_Task-6_Print_Details_Kwargs.py
def print_details(**kwargs):
    for key,values in kwargs.items():
        print(f"{key} : {values}")
d={"name":" ","age":" ","city":" "}
#n=input("Enter your name : ")
#d["name"]=n
#a=int(input("Enter your age : "))
#d["age"]=a
#c=input("Enter your name : ")
#d[]
for i in d:
    n=input(f"enter your {i} : ")
    d[i]=n
print_details(**d)
        
    