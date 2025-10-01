# Import date, json.
import json
from datetime import datetime

expenses = []

#  Load Expenses from Json at the beggining.
try:
    with open("expenses.json", "r") as f:
        data = json.load(f)

    # Validate list of dictionaries with correct keys.
    if isinstance(data, list):
        valid_expenses = []
        for item in data:
            if (isinstance(item, dict) and
                "amount" in item and
                "category" in item and
                "description" in item and
                "date" in item):
                valid_expenses.append(item)
        expenses = valid_expenses
    else:
        print("Warning: expenses.json format invalid. Starting empty. ")
        expenses = []
    
except FileNotFoundError:
    expenses = []
except json.JSONDecodeError:
    print("Warning: expenses.json is corrupted. Starting empty.")
    expenses = []

# Function to save on EXPENSES in JSON

def save_expenses():
        with open("expenses.json", "w") as f:
            json.dump(expenses, f, indent = 4) 

def add_expense():
    global expenses 
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")
    description = input("Enter description (Expense/Merchant name): ")
    
    # Date for defect and shorted
    while True:
        today_str = datetime.now().strftime("%d%m%Y")
        date_input = input(f"Enter date(DDMMYY or DDMMYYYY) [default {today_str}]: ")

        if not date_input:
            date = today_str #If no input, the system will auto-populate today's date.
            break
        elif len(date_input) == 6:
            try:
                date_obj = datetime.strptime(date_input, "%d%m%Y")
                date = date_obj.strftime("%d%m%Y") #convert to larger format
                break
            except ValueError:
                print("Invalid date. Please enter a valid date in DDMMYY format.")

        elif len(date_input) == 8: #Complete Format
            try:
                date_obj = datetime.strptime(date_input,"%d%m%Y")
                date = date_obj.strftime("%d%m%Y")
                break
            except ValueError:
                print("Invalid date. Please enter a valid date in DDMMYYYY format.")
        else:
            print("Invalid input. Enter either 6 digits (DDMMYY) or 8 digits (DDMMYYYYY).")

    expense = {
        "amount": amount,
        "category": category,
        "description": description,
        "date": date,
         }
    expenses.append(expense)
    save_expenses() #Save in JSON
    print("Expense added!")

# Function to delete expense
   
def delete_expense():
    global expe
    if not expenses:
        print("No expenses to delete.")
        return
    for i, e in enumerate(expenses):
        print(f"{i+1}. {e['date']} - {e['category']} - Q{e['amount']} - {e['description']}")
    
    choice = int(input("\nEnter the number of expenses to delete"))
    if 1 <= choice <= len(expenses):
        removed = expenses.pop(choice-1)
        save_expenses() #save in changes in Json
        print(f"Removed: {removed}")
    else:
        print("Invalid choice.")

# Function to Categorize by type.

def view_by_category():
    if not expenses:
        print("No expenses to show :( Enjoy the life bro.")
        return
    categories = {}
    for e in expenses:
        if e['category'] not in categories:
            categories[e['category']] = []
        categories[e['category']].append(e)

    for cat, items in categories.items():
        print(f"\nCategory: {cat}")
        for item in items:

            readble_date = datetime.strptime(item['date'], "%d%m%Y").strftime("%d/%m/%Y")
            print(f"{item['date']} - Q{item['amount']} - {item['description']}")

#Create CLI menu

def main_menu():

    while True:
        print("\nExpense Tracker")
        print("1. Add Expense")
        print("2. Delete Expense")
        print("3. View Expenses by Category")
        print("4 Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            delete_expense()
        elif choice == "3":
            view_by_category()
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid choice, try again. ")

# Execute the program

if __name__ == "__main__":
    main_menu()

