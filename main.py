from datetime import datetime 
import json

try:

    with open("expenses.json","r")as file:
        expenses = json.load(file)

except:

    expenses = []

def save_exp():

    with open("expenses.json","w")as file:

        json.dump(expenses,file,indent=4)

while True:

    print("\n===== Expense Tracker =====")

    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Delete Expense")
    print("5.Category Summary")
    print("6. Monthly Report")
    print("7.Exit")

    choice = input("Enter Your Choice : ")

    # ADD EXPENSE
    if choice == "1":

        title = input("Enter expense name : ")

        amount = float(input("Enter amount : "))

        payment = input("Select payment method : ")

        category = input("Category of expense : ")

        expense = {
            "title": title,
            "amount": amount,
            "payment": payment,
            "category": category,
            "date": datetime.now().strftime("%d-%m-%Y %H:%M")
        }

        expenses.append(expense)

        save_exp()

        print("\nExpense Added Successfully!")

    # VIEW EXPENSES
    elif choice == "2":

        print("\n===== All Expenses =====")

        if len(expenses) == 0:
            print("No expenses found.")

        else:

            for index, expense in enumerate(expenses):

                print("\nExpense Number :", index)

                print("Title :", expense["title"])

                print("Amount :", expense["amount"])

                print("Payment :", expense["payment"])

                print("Category :", expense["category"])

                print("Date :",expense["date"])

    # TOTAL EXPENSE
    elif choice == "3":

        total = 0

        for expense in expenses:
            total += expense["amount"]

        print("\n===== Total Expense =====")

        print("Total Amount Spent :", total)

    # DELETE EXPENSE
    elif choice == "4":

        print("\n===== Delete Expense =====")

        if len(expenses) == 0:

            print("No expenses to delete.")

        else:

            for index, expense in enumerate(expenses):

                print(index, "-", expense["title"], "-", expense["amount"])

            delete_index = int(input("\nEnter expense number to delete : "))

            if 0 <= delete_index < len(expenses):

                deleted = expenses.pop(delete_index)

                save_exp()

                print("\nDeleted Expense :", deleted["title"])

            else:

                print("Invalid Expense Number!")
    elif choice == "5":
        print("\n====Category Wise Expenses====")

        if len(expenses)==0:

            print("No Expenses Found ")

        else:

            category_total = {}

            for expense in expenses:

                category = expense["category"]

                amount = expense["amount"]

                if category in category_total:
                    category_total[category]+=amount
                
                else:
                    category_total[category] = amount

                for category,total in category_total.items():

                    print(category,"=",total)
    elif choice =="6":

        print("\n====Monthly Report====")

        if len(expenses)==0:
            print("No Expenses Found")

        else:
            monthly_total = {}

            for expense in expenses:
                expense_date = datetime.strptime(
                    expense["date"],
                    "%d-%m-%Y %H:%M"
                )

            month_year = expense_date.strftime("%B %Y")

            if month_year in monthly_total:

                monthly_total[month_year]+=expense["amount"]

            else:
                monthly_total[month_year] = expense["amount"]

            for month, total in monthly_total.items():

                print(month,"=",total)


    # EXIT
    elif choice == "7":

        print("Exiting Program...")
        break

    else:

        print("Invalid Choice!")