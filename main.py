import json


def display_menu():
    expense_list = load_expenses()
    print("==== EXPENSE TRACKER ====\n"
          "1.Add expense\n"
          "2.View expenses\n"
          "3.Calculate total\n"
          "4.Filter by category\n"
          "5.Delet expense\n"
          "6.Exit")
    while True:
        while True:
            try:
                choice = int(input("Enter your choice: "))
                break
            except ValueError:
                print("Please enter a number.")
        handle_choice(choice, expense_list)

def add_expense(expense_list):
    description = input("Enter description: ")
    while True:
        try:
            amount = float(input("Enter amount: "))
            while True:
                if amount <= 0:
                    amount = float(input("Enter amount greater than zero: "))
                else: break
            break
        except ValueError:
            print("Please enter a number.")


    category = input("Enter category: ")

    # First we creat the dictionary
    expense = {
        "description": description,
        "amount": amount,
        "category": category
    }

    # Then we append the dict to our list
    expense_list.append(expense)
    # Save the data
    save_expenses(expense_list)

    print("Expense added successfully!")

def view_expenses(expense_list):
    if check_empty(expense_list): return
    for i, expense in enumerate(expense_list, start=1):
        print(i, ".", expense["description"], "|", expense["amount"], "|", expense["category"], "ILS")

def calculate_total(expense_list):
    if check_empty(expense_list): return
    total = 0
    for expense in expense_list:
        total += expense["amount"]
    print(f"Total expenses: {total:.2f} ILS")

def check_empty(expense_list):
    if not expense_list:
        print("No expenses found.")
        return True
    return False

def filter_by_category(expense_list):
    if check_empty(expense_list): return
    new_list = []
    categories = input("Enter category: ")
    for expense in expense_list:
        if expense["category"].lower() == categories.strip().lower():
            new_list.append(expense)

    # Check if the category exist
    if check_empty(new_list):
        return

    view_expenses(new_list)
    calculate_total(new_list)

def delete_expense(expense_list):
    if check_empty(expense_list): return
    view_expenses(expense_list)
    while True:
        try:
            number = int(input("Enter expense number: "))
            break
        except ValueError:
            print("Please enter a number.")

    if 1 <= number <= len(expense_list):
        expense_list.pop(number - 1)
        # deleting the data from JSON
        save_expenses(expense_list)
        print("Expense deleted successfully!")
    else:
        print("Please enter a valid number.")


def save_expenses(expense_list):
    with open("expenses.json", "w") as file:
        json.dump(expense_list, file, indent=4)


def load_expenses():
    try:
        with open("expenses.json","r") as file:
            expense_list = json.load(file)
            return expense_list
    except FileNotFoundError:
        return []



def handle_choice(choice, expense_list):
    match choice:
        case 1:
            print("Adding an expense...")
            add_expense(expense_list)
        case 2:
            print("Viewing expenses...")
            view_expenses(expense_list)
        case 3:
            print("Calculating total...")
            calculate_total(expense_list)
        case 4:
            print("Filtering by category...")
            filter_by_category(expense_list)
        case 5:
            print("Deleting expense...")
            delete_expense(expense_list)
        case 6:
            print("Exiting...")
            exit()
        case _:
            print("Invalid selection")


if __name__=="__main__":
    display_menu()