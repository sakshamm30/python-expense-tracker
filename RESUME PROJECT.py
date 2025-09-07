import csv

def add_expense(date, category, amount):
    with open("expenses.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([date, category, amount])

def view_expenses():
    with open("expenses.csv", "r") as f:
        reader = csv.reader(f)
        print("Date | Category | Amount")
        for row in reader:
            print(" | ".join(row))

def total_expenses():
    total = 0
    with open("expenses.csv", "r") as f:
        reader = csv.reader(f)
        for row in reader:
            total += float(row[2])
    print(f"Total Expenses: ₹{total}")

# Example usage
add_expense("2025-09-07", "Food", 250)
add_expense("2025-09-07", "Travel", 100)
view_expenses()
total_expenses()
 