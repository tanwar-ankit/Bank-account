class BankAccount:
    def __init__(self, accountnumber, balance):
        self.accountnumber = accountnumber
        self.balance = balance

    def deposit(self, add_amount):
        self.balance = self.balance + add_amount
        print("Amount deposited:", add_amount)
        print("Updated balance:", self.balance)

    def withdraw(self, wid_amount):
        self.balance = self.balance - wid_amount
        print("Amount withdrawn:", wid_amount)
        print("Remaining balance:", self.balance)


class SavingAccount(BankAccount):
    def __init__(self, accountnumber, balance, interest_rate):
        super().__init__(accountnumber, balance)
        self.interest_rate = interest_rate

    def interest_added(self):
        interest = (self.balance * self.interest_rate) / 100
        self.balance += interest
        print("Interest added:", interest)


accountnumber = int(input("Enter the account number: "))
balance = float(input("Enter the balance: "))
interest_rate = float(input("Enter the interest rate: "))

e1 = SavingAccount(accountnumber, balance, interest_rate)

add_amount = float(input("Enter the amount to deposit: "))
e1.deposit(add_amount)


wid_amount = float(input("Enter the amount to withdraw: "))
e1.withdraw(wid_amount)

e1.interest_added()

print("Final balance:", e1.balance)