"""
=========================================
Task 7 - Functions
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Refactor your code by creating the following functions.

Required functions:

- show_expenses(expenses)
- calculate_total(expenses)
- highest_expense(expenses)

Call all functions in your program and display their outputs.
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]
def show_expenses(expenses):
    no = 1
    for item in expenses:
        print(no, item["category"], item["amount"])
        no += 1

def calculate_total(expenses):
    total = 0
    for item in expenses:
        total += item["amount"]
    return total

def highest_expense(expenses):
    highest = expenses[0]
    for item in expenses:
        if item["amount"] > highest["amount"]:
            highest = item
    return highest

show_expenses(expenses)
print("Total Expense: Rp", calculate_total(expenses))

top = highest_expense(expenses)
print("Highest Expense:", top["category"], "Rp", top["amount"])