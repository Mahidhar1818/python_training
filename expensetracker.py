import json
import os
expenses=[]
budget=0
#load existing expenses
def load_expenses():
    global expenses
    if os.path.exists("expenses.txt"):
        with open ("expenses.txt","r") as file:
            expenses=json.load(file)
#save expenses
def save_expenses():
    with open("expenses.txt","w")as file:
        json.dump(expenses,file,indent=4)
#add expenses
def add_expenses():
    print("\n---- Add Expenses ----")
    date=input("enter date(DD-MM-YYYY):")
    category=input("enter category:")
    description=input("enter description:")
    try:
        amount=float(input("enter amount:"))
        if amount<=0:
            print("amount must be greater than zero.")
            return
    except ValueError:
        print("please enter a valid amount. ")
        return 
    expense={
        "date":date,
        "category":category,
        "description":description,
        "amount":amount
    }
    expenses.append(expense)
    save_expenses()
    print("Expenses added successfully!")
#view all expenses
def view_expenses():
    print("\n--- All Expenses ---")
    if len(expenses)==0:
        print("No expenses Found")
        return
    for index,expense in enumerate(expenses,start=1):
        print("\n Expenses ID:",index)
        print("Date:",expense["date"])
        print("Category:",expense["category"])
        print("Description:",expense["description"])
        print("Amounr:Rs.",expense["amount"])
#calculate total expenses
def total_expenses():
    total=0
    for expense in expenses:
        total=total+expense["amount"]
    print("\n Total Expenses: Rs.",total)
#category wise summary
def category_summary():
    summary={}
    for expense in expenses:
        category=expense["category"]
        amount=expense["amount"]
        if category in summary:
            summary[category]+=amount
        else:
          summary[category]=amount
    print("\n ---Category summary ---")
    for category,amount in summary.items():
        print(category, ":Rs. ",amount)
#Search expenses
def search_expenses():
    category=input("Enter categories to search:")
    found=False
    for expense in expenses:
        if expense["category"].lower()==category.lower():
            print(expense)
            found=True
    if not found:
        print("No matching expenses found. ")
#delete expenses
def delete_expenses():
    view_expenses()
    if len(expenses)==0:
        return 
    try:
        expense_id=int(input("Enter expenses ID to delete:"))
        if 1<=expense_id<=len(expenses):
            expenses.pop(expense_id-1)
            save_expenses()
            print("Expense delete successfully")
        else:
            print("Invalid expense ID:")
    except ValueError:
        print("please enter a valid number.")
#set and check budget
def set_budget():
    global budget
    try:
        budget=float(input("Enter monthlybuudget:"))
        if budget<=0:
            print("Budget must be greater than zero.")
            return
        total=sum(expense["amount"]for expense in expenses)
        print("Total spent :Rs. ",total)
        print("Remaining budget:Rs.",budget-total)
        if total>budget:
            print("Warning! YOu exceeded your budget.")
    except ValueError:
        print("Invalid budget amount.")
#main application
def main():
    load_expenses()
    while True:
        print("\n ========= PERSONAL EXPENSES TRACKER ============ ")
        print("1. Add Expenses")
        print("2. View Expenses")
        print("3. Total Expenses")
        print("4. Category Expenses")
        print("5. Search Expenses")
        print("6. Delete Expenses")
        print("7. Select Budget")
        print("8. Exit")
        choice=input("Enter Your Choice:")
        if choice =="1":
            add_expenses()
        elif choice=="2":
            view_expenses()
        elif choice=="3":
            total_expenses()
        elif choice=="4":
            category_summary()
        elif choice=="5":
            search_expenses()
        elif choice=="6":
            delete_expenses()
        elif choice=="7":
            set_budget()
        elif choice=="8":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Inavlid Choice. Try again")
main()