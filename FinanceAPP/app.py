import json
class Account:
    def __init__(self, bal):
        self.bal = bal
        self.transaction = []

    def print_bal(self):
        print(f"Current balance: Rs.{self.bal}")

    def load_data(self):
        with open("C:\\Users\\ishpr\\Documents\\Coding\\Python\\FinanceAPP\\data.json", "r") as file:
            data = json.load(file)

        self.bal = data["balance"]
        self.transaction = data["transactions"]

    def debit(self, amount):
        self.bal -= amount
        self.transaction.append(["-", amount])
        print(f"Rs.{amount} were debited from your account.")
        self.print_bal()

    def credit(self, amount):
        self.bal += amount
        self.transaction.append(["+", amount])
        print(f"Rs.{amount} were credited to your account.")
        self.print_bal()

    def show_transactions(self):
        print("\nTransaction History:")

        for i in self.transaction:
            print(f"{i[0]} Rs.{i[1]}")
            
    def save_data(self):
        data = {
            "balance": self.bal,
            "transactions": self.transaction
        }
        with open("C:\\Users\\ishpr\\Documents\\Coding\\Python\\FinanceAPP\\data.json", "w") as file:
            json.dump(data, file)


def start():
    myacc.load_data()
    action = input("To check balance: B.\nTo Credit: C.\nTo Debit: D.\nTo view Transactions: T.\n").lower()
    if action == "c":
        amount = int(input("Enter your amount:"))
        myacc.credit(amount)
    elif action == "d":
        amount = int(input("Enter your amount:"))
        myacc.debit(amount)
    elif action == "b":
        myacc.print_bal()
    elif action == "t":
        myacc.show_transactions()
    myacc.save_data()

myacc = Account(0)
myacc.load_data()

start()