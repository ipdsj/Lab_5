class BankAccount:
    def __init__(self,account_holder,account_number,balance):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance
    def deposit(self,amount):
        self.balance += amount
    def withdraw(self,amount):
        if self.balance >= amount:
            self.balance -= amount
        else:
            print("Not enough money")
    def show_balance(self):
        print(f"Current balance = {self.balance}")
o1=BankAccount("Sagun",521730,1000)
amt1=int(input("Enter the amount you want to deposit: "))
o1.deposit(amt1)
o1.show_balance()
amt2=int(input("Enter the amount you want to withdraw: "))
o1.withdraw(amt2)
o1.show_balance()