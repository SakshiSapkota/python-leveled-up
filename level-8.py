"""Expense Tracker with Pandas and Matplotlib
Same expense tracker but now we add two things:

Pandas to analyze the data
Matplotlib to draw a chart of spending by category"""

import json
import os
from datetime import date
import pandas as pd
import matplotlib.pyplot as plt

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

        print("Categories: Food, Transport, Shopping, Bills, Entertainment,Health, Gaming , Other")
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

    def get_dataframe(self):
        return pd.DataFrame(self.expenses)

    def show_summary(self):
        if len(self.expenses) == 0:
            print("No expenses recorded yet.")
            return

        df = self.get_dataframe()

        summary = df.groupby("category")["amount"].sum()

        print("\n======= EXPENSE SUMMARY =======")
        for category, total in summary.items():
            print(f"{category:15} : {total:.2f}")
        print("================================")
        print(f"Total spent      : {df['amount'].sum():.2f}")
        print(f"Average expense  : {df['amount'].mean():.2f}")
        print(f"Biggest expense  : {df['amount'].max():.2f}")
        print(f"smallest expenses : {df['amount'].min():.2f}")

    def show_chart(self):
        if len(self.expenses) == 0:
            print("No expenses recorded yet.")
            return

        df = self.get_dataframe()

        summary = df.groupby("category")["amount"].sum()

        summary.plot(kind="bar", color="steelblue", edgecolor="black")

        plt.title("Spending by Category")
        plt.xlabel("Category")
        plt.ylabel("Amount Spent")
        plt.tight_layout()
        plt.show()

    def show_all(self):
        if len(self.expenses) == 0:
            print("No expenses recorded yet.")
            return

        df = self.get_dataframe()
        print("\n======= ALL EXPENSES =======")
        print(df.to_string(index=False))

    def run(self):
        while True:
            print("\n======= EXPENSE TRACKER =======")
            print("1. Now what did you buy aagain?😒")
            print("2. See your spending you rich bastard🫠")
            print("3. That's your lifeline you crab👺")
            print("4. Are you still alive after these all!😵‍💫")
            print("5. Exit")
            print("================================")
            choice = input("Enter your choice (1-5): ")

            if choice == "1":
                self.add_expense()
            elif choice == "2":
                self.show_summary()
            elif choice == "3":
                self.show_chart()
            elif choice == "4":
                self.show_all()
            elif choice == "5":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Try again.")

app = ExpenseTracker()
app.run()


