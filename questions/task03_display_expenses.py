"""
=========================================
Task 3 - Display Expenses
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Display all expenses in a readable format.

Expected output:

No  Category                  Amount

1   Food and Beverage         50000
2   Transportation            20000
3   Entertainment            100000
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

print(f"{'No':<3} {'Category':<25} {'Amount'}")
print()
for i, item in enumerate(expenses, start=1):
    print(f"{i:<3} {item['category']:<25} {item['amount']}")
    