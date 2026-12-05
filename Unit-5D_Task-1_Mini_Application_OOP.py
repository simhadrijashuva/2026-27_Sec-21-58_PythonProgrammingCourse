# Unit 5D Task 1: Mini application using OOP (Bank Account Management)

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance = self.__balance + amount
            print(f"Deposited: {amount}")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount.")
        elif amount > self.__balance:
            print("Insufficient balance.")
        else:
            self.__balance = self.__balance - amount
            print(f"Withdrawn: {amount}")

    def display(self):
        print(f"Account Holder: {self.owner}")
        print(f"Current Balance: {self.__balance}")


account = BankAccount("Anu")
account.deposit(500)
account.withdraw(200)
account.display()
