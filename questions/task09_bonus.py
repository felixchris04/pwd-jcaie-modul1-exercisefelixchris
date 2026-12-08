"""
=========================================
Bonus Task - Expense Tracker Application
=========================================

Congratulations!

Now it's time to combine everything you've learned.

Create a complete Expense Tracker application using the
functions you implemented in the previous tasks.

Your application should display the following menu:

========== Expense Tracker ==========

1. Add Expense
2. View Expenses
3. Calculate Total Expense
4. Search Expense
5. Save Expenses
6. Exit

Choose:

-----------------------------------------

Requirements

1. Store all expenses in a list.
2. Implement the following functions:

- add_expense(expenses)
- show_expenses(expenses)
- calculate_total(expenses)
- search_expense(expenses)
- save_expenses(expenses)

3. Use a loop so the menu keeps appearing until the user
   chooses Exit.

4. Call the appropriate function based on the user's menu choice.

5. Validate the expense category using the following options:

- Food and Beverage
- Transportation
- Payment and Installation
- Entertainment
- Others

6. Save all expenses to:

data/expenses.txt

-----------------------------------------

Example

========== Expense Tracker ==========

1. Add Expense
2. View Expenses
3. Calculate Total Expense
4. Search Expense
5. Save Expenses
6. Exit

Choose: 1

Category: Food and Beverage
Amount: 50000

Expense added successfully!

-----------------------------------------

This task combines all concepts from Week 1:

✓ Variables
✓ Data Types
✓ Collections
✓ Conditional Statements
✓ Loops
✓ Functions
✓ File Handling
"""

valid_categories = ["Food and Beverage", "Transportation", "Payment and Installation", "Entertainment", "Others"]
expenses = []

def add_expense(expenses):
    cat = input("Category: ")
    if cat not in valid_categories:
        return print("Invalid category!")
    expenses.append({"category": cat, "amount": int(input("Amount: "))})
    print("Expense added successfully!")

def show_expenses(expenses):
    print(f"{'No':<3} {'Category':<25} {'Amount'}")
    for i, x in enumerate(expenses, 1):
        print(f"{i:<3} {x['category']:<25} {x['amount']}")

def calculate_total(expenses):
    print(f"Total Expense: Rp{sum(x['amount'] for x in expenses)}")

def search_expense(expenses):
    cat = input("Enter category: ")
    matches = [x for x in expenses if x["category"] == cat]
    if not matches:
        return print("Expense not found.")
    for x in matches:
        print(f"{x['category']} : Rp{x['amount']}")

def save_expenses(expenses):
    with open("data/expenses.txt", "w") as f:
        for x in expenses:
            f.write(f"{x['category']},{x['amount']}\n")
    print("Expenses successfully saved.")

menus = {"1": add_expense, "2": show_expenses, "3": calculate_total, "4": search_expense, "5": save_expenses}

while True:
    print("\n========== Expense Tracker ==========\n1. Add Expense\n2. View Expenses\n3. Calculate Total Expense\n4. Search Expense\n5. Save Expenses\n6. Exit")
    choice = input("\nChoose: ")
    if choice == "6":
        break
    elif choice in menus:
        menus[choice](expenses)
    else:
        print("Invalid choice!")