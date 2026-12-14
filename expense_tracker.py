# expense_tracker.py
import csv
import os
from collections import defaultdict

FILE = "expenses.csv"

def add_expense():
    date = input("Date (YYYY-MM-DD): ")
    category = input("Category (Food/Travel/Shopping/Other): ")
    try:
        amount = float(input("Amount: "))
    except:
        print("Error: Amount number me daalo!")
        return
    if amount <= 0:
        print("Error: Amount 0 se bada hona chahiye!")
        return
    note = input("Note: ")

    file_exists = os.path.exists(FILE)
    with open(FILE, 'a', newline='') as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["date", "category", "amount", "note"])
        writer.writerow([date, category, amount, note])
    print("Expense save ho gaya!")

def monthly_summary():
    month = input("Month daalo (YYYY-MM jaise 2026-12): ")
    total = 0
    per_category = defaultdict(float)
    largest = None

    if not os.path.exists(FILE):
        print("Abhi koi data nahi hai!")
        return

    with open(FILE) as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["date"].startswith(month):
                amt = float(row["amount"])
                total += amt
                per_category[row["category"]] += amt
                if largest is None or amt > largest[0]:
                    largest = (amt, row)

    print(f"\n--- Summary for {month} ---")
    print(f"Total Spent: {total}")
    print("Per Category:")
    for cat, amt in per_category.items():
        print(f"  {cat}: {amt}")
    if largest:
        print(f"Largest Expense: {largest[0]} - {largest[1]}")

while True:
    print("\n1. Add Expense")
    print("2. Monthly Summary")
    print("3. Exit")
    choice = input("Choose: ")
    if choice == "1":
        add_expense()
    elif choice == "2":
        monthly_summary()
    elif choice == "3":
        break
    else:
        print("Galat choice!")
