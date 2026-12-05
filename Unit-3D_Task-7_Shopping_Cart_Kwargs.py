#Implement a Python program that defines a function shopping_cart(**products) to print each item with its price in ₹, compute the total, and call it as shopping_cart(apple=15, orange=12, mango=10)
def shopping_card(**products):
    for i,y in products.items():
        print(f"{i} : ₹{y}")
# taking input from the user
d={}

for i in range(3):
    key=input("Enter a product : ")
    value=int(input("Enter its price : "))
    d[key]=value

shopping_card(**d)

def shopping_cart(**products):
    total=0
    for i,y in products.items():
        total+=y
    print(f"total = {total}")
    
shopping_cart(**d)

