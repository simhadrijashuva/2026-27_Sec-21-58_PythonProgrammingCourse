# Unit 3D Task 11 (Optional): Bank balance global vs local

balance = 1000


def deposit(amount):
    global balance
    balance = balance + amount
    print("After deposit, balance =", balance)


def show_local_balance():
    balance = 0
    print("Inside local function, balance =", balance)


print("Start:", balance)
deposit(500)
print("Account balance:", balance)
show_local_balance()
print("Account balance still:", balance)
