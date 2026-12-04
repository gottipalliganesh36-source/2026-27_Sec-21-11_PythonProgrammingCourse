class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposited:", amount)
        else:
            print("Invalid deposit amount")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance or invalid amount")

    def display(self):
        print("Owner:", self.owner)
        print("Balance:", self.__balance)


# Create account
acc = BankAccount("Anu", 1000)

# Deposit
acc.deposit(500)

# Withdraw
acc.withdraw(200)

# Display
acc.display()