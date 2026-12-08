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
    print(f"{'No':<3} {'Category':<25} {'Amount'}")
    for i, item in enumerate(expenses, start=1):
        print(f"{i:<3} {item['category']:<25} {item['amount']}")

def calculate_total(expenses):
    return sum(item["amount"] for item in expenses)

def highest_expense(expenses):
    return max(expenses, key=lambda x: x["amount"])

show_expenses(expenses)
print(f"\nTotal Expense: Rp{calculate_total(expenses)}")

top = highest_expense(expenses)
print(f"\nHighest Expense\nCategory : {top['category']}\nAmount   : Rp{top['amount']}")