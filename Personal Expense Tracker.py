

file = "expenses.txt"

def welcome():
    print("Welcome to Your Personal Expense Tracker")
    print("----------------------------------------")
    print("1. Add Expenses")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Delete Expenses")
    print("5. Exit Expenses Program")
    print("----------------------------------------")
    print()

def load_expenses():
    expenses = []

    try:
        with open(file, "r") as f:
            for line in f:
                category, amount = line.strip().split(":")
                expenses.append({"category": category , "amount": amount})

    except FileNotFoundError:
        print("File Not Found")
    except Exception as e:
        print(e)
    return expenses



def save_expenses(expenses):
    with open(file, "w") as f:
        for e in expenses:
            f.write(f"{e['category']}:{e['amount']}")

def add_expenses(expenses): 
    try:
        category = input("Enter Category: ")
        amount = float(input("Enter Your Amount: "))
        expenses.append({"category": category , "amount": amount})
        save_expenses(expenses)
        print("Expenses Added Successfully")

    except ValueError:
        print("Invalid Amount Input")

    except Exception as e:
        print(e)


def view_expenses(expenses):
    if not expenses:
        print("\n There are No Expenses Found")
        return

    print("\nExpenses: ")
    i = 1
    for e in expenses:
        print(f"{i}. {e['category']} : {e['amount']}$")
    print()

def total_expenses(expenses):
    total = 0
    for e in expenses:
        total += e['amount']
    print(f"Your Total Expenditure is: {total}$")


def remove_expenses(expenses):
    if not expenses:
        print("\n There are No Expenses Found")
        return

    view_expenses(expenses)
    try:
        number = int(input("Enter Your Number: "))
        if number >= 1 and number <= len(expenses):
            removed = expenses.pop(number - 1)
            save_expenses(expenses)
            print(f" Removed: {removed["category"]} - {removed["amount"]}")
        else:
            print("Invalid Number")
    except ValueError:
        print("Enter a Valid Number. \n")


def main():
    welcome()
    expenses = load_expenses()
    while True:
        choice = input("Enter Your Choice: ")
        if choice == "1":
            add_expenses(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            total_expenses(expenses)


        elif choice == "4":
            remove_expenses(expenses)

        elif choice == "5":
            print("Thank you for using this program")
            return
        else:
            print("Invalid Choice")


main()










