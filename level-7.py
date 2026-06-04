"""Expense Tracker
You spend money every day. This program will track where your money is going. 
You can add expenses, see a summary of how much you spent per category, and see your total spending.
This is a real life useful program and it uses everything you learned plus introduces some new things."""

import json
import os
from datetime import date

FILENAME = "expenses.json"

class ExpenseTracker:

    def __init__(self):
        self.expenses = self.load_expenses()

    def load_expenses(self):
        if os.path.exists(FILENAME):
            with open(FILENAME, "r") as file:
                return json.load(file)
        return []

    def save_expenses(self):
        with open(FILENAME, "w") as file:
            json.dump(self.expenses, file)

    def add_expense(self):
        description = input("What did you spend on? ")
        if description.strip() == "":
            print("Description cannot be empty.")
            return

        while True:
            try:
                amount = float(input("How much did you spend? "))
                if amount <= 0:
                    print("Amount must be greater than 0.")
                else:
                    break
            except ValueError:
                print("That is not a valid number. Try again.")

        print("Categories: Food, Transport, Shopping, Bills, Entertainment, Other")
        category = input("Enter category: ").strip().capitalize()

        today = str(date.today())

        self.expenses.append({
            "description": description,
            "amount": amount,
            "category": category,
            "date": today
        })

        self.save_expenses()
        print(f"Expense of {amount} added under {category}!")

    def show_summary(self):
        if len(self.expenses) == 0:
            print("No expenses recorded yet.")
            return

        total = 0
        category_totals = {}

        for expense in self.expenses:
            amount   = expense["amount"]
            category = expense["category"]
            total   += amount

            if category in category_totals:
                category_totals[category] += amount
            else:
                category_totals[category] = amount

        print("\n======= EXPENSE SUMMARY =======")
        for category, spent in category_totals.items():
            print(f"{category:15} : {spent:.2f}")
        print("================================")
        print(f"Total spent      : {total:.2f}")

    def show_all(self):
        if len(self.expenses) == 0:
            print("No expenses recorded yet.")
            return
        print("\n======= ALL EXPENSES =======")
        for expense in self.expenses:
            print(f"{expense['date']} | {expense['category']:15} | {expense['description']:20} | {expense['amount']:.2f}")

    def run(self):
        while True:
            print("\n======= EXPENSE TRACKER =======")
            print("1. Add expense")
            print("2. Show summary")
            print("3. Show all expenses")
            print("4. Exit")
            print("================================")
            choice = input("Enter your choice (1-4): ")

            if choice == "1":
                self.add_expense()
            elif choice == "2":
                self.show_summary()
            elif choice == "3":
                self.show_all()
            elif choice == "4":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Try again.")

app = ExpenseTracker()
app.run()