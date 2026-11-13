from cmath import nan, inf
from collections import defaultdict
from expense_tracker.storage import save_expenses

def total_expenses(expenses):
    total_ = 0
    for expense in expenses:
         total_ += expense['amount']
    return total_

def spending_by_category(expenses):
    cate_dict = defaultdict(float)
    for expense in expenses:
        cate_dict[expense['category'].lower()] += expense['amount']
    return cate_dict

def add_expense(expenses, path):
    while True:
            expense_description = input("Enter expense description | Press q to quit: ")
            expense_description = expense_description.lower()
            if expense_description == 'q':
                return

            while True:
                    try:
                        expense_amount = float(input("Enter expense amount | Press 0 to quit: "))
                        if expense_amount < 0:
                            print("Invalid amount")
                        elif expense_amount == 0:
                            return
                        else:
                            break
                    except ValueError:
                        print("Invalid amount")

            expense_category = input("Enter expense category | Press q to quit: ")
            expense_category = expense_category.lower()
            if expense_category == 'q':
                return

            expenses.append({"description": expense_description, "amount" : expense_amount, "category" : expense_category})
            save_expenses(expenses,path)

            while True:
                cont_or_quit = input("Press c to continue, q to quit | Press q to quit: ").lower()

                if cont_or_quit == 'q':
                    save_expenses(expenses,path)
                    return
                elif cont_or_quit == 'c':
                    break
                else:
                    print("Invalid input")

def update_expense_amount(expenses, path):
    while True:
        try:
            exp_to_upd = int(input("Enter the corresponding number of the expense you want to update | Press 0 to quit: "))
            if exp_to_upd == 0:
                return
            if exp_to_upd < 0:
                print("Invalid input")
                continue
            elif exp_to_upd > len(expenses):
                print("Expense not listed")
                continue
            else:
                upd_expense_amount = float(input("Enter new amount | Press 0 to quit: "))
                if upd_expense_amount == 0:
                    return
                expenses[exp_to_upd - 1]['amount'] = upd_expense_amount
                print(f"Expense {exp_to_upd} updated successfully")
                while True:
                    next_move = input("Press q to quit, c to continue: ")
                    next_move = next_move.lower()
                    if next_move == 'q':
                        save_expenses(expenses,path)
                        return
                    elif next_move == 'c':
                        break
                    else:
                        print("Invalid input, enter q to quit, or c to continue: ")
                        continue
        except ValueError:
            print("Invalid number")

def delete_expense(expenses, path):
    while True:
        try:
            exp_to_del = int(input("Enter the corresponding number of the expense you want to delete | Press 0 to quit: "))
            if exp_to_del == 0:
               return
            elif exp_to_del < 0:
                print("Invalid input")
                continue
            elif exp_to_del > len(expenses):
                print("Expense not listed")
                continue
            else:
                del expenses[exp_to_del - 1]
                print(f"Expense {exp_to_del} deleted successfully")
                while True:
                    next_move = input("Press q to quit, c to continue: ")
                    next_move = next_move.lower()
                    if next_move == 'q':
                        save_expenses(expenses,path)
                        return
                    elif next_move == 'c':
                        break
                    else:
                        print("Invalid input, enter q to quit, or c to continue: ")
                        continue

        except ValueError:
            print("Invalid input, enter an integer")
            continue



