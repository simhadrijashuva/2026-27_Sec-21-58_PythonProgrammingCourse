#Implement a Python program that defines a function using **kwargs to display a student's name and subject marks
def students(**overview):
    for i,y in overview:
        print(f"{i} : {y}")

d={"name":"","roll no.":"","marks":""}
for i in d:
    n=input(f" Enter the {i} :")
    d[i]=n

students(**d)
    