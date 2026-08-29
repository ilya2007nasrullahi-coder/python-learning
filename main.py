class Bank :
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
    def deposit(self, amount):
        self.balance += amount
    def withdraw(self, amount):
        self.balance -= amount
    def __str__(self):
        return f"Name: {self.name}, Balance: {self.balance}"
    def __repr__(self):
        return f"Name: {self.name}, Balance: {self.balance}"
    def display(self):
        return f"Name: {self.name}, Balance: {self.balance}"
