from itertools import groupby
from functools import reduce

# Expense data
expenses = [
    {"category": "Food", "amount": 250},
    {"category": "Travel", "amount": 500},
    {"category": "Food", "amount": 300},
    {"category": "Shopping", "amount": 1200},
    {"category": "Travel", "amount": 700},
    {"category": "Bills", "amount": 1500},
    {"category": "Food", "amount": 450},
]

# Sort expenses by category
expenses = sorted(expenses, key=lambda x: x["category"])

print("=" * 50)
print("SORTED EXPENSES")
print("=" * 50)

for expense in expenses:
    print(expense)

print("\n" + "=" * 50)
print("CATEGORY SUMMARY")
print("=" * 50)

#Group by category
groups = groupby(expenses, key=lambda x: x["category"])

#Calculate total for each category
for category, items in groups:

    items = list(items)

    total = reduce(
        lambda total, item: total + item["amount"],
        items,
        0
    )

    print(f"{category:<10} : ₹{total}")

# Calculate overall expense
overall = reduce(
    lambda total, item: total + item["amount"],
    expenses,
    0
)

print("\n" + "=" * 50)
print("OVERALL EXPENSE")
print("=" * 50)
print(f"₹{overall}")