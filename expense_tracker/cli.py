from expense_tracker.storage import load_expenses
from expense_tracker.reports import total_expenses, spending_by_category, add_expense, update_expense_amount, delete_expense

def view_expenses(expenses):
    for index,expense in enumerate(expenses):
        print(f"{index + 1}. {expense['description']} - ${expense['amount']} - ({expense['category']})")

def main(path="expenses.csv"):
    expenses_ = load_expenses(path)
    view_expenses(expenses_)

    while True:
       try:
            initial_input = int(input("""Enter a number shown to perform corresponding action: 
                                0. Quit Program
                                1. Add expense
                                2. View expenses
                                3. View expense by category
                                4. Update expense amount
                                5. Delete expense
                                6. View expense total                                
                                : """))
            if initial_input == 0:
                break
            elif initial_input == 1:
                add_expense(expenses_, path)
            elif initial_input == 2:
                view_expenses(expenses_)
            elif initial_input == 3:
                for category,total in spending_by_category(expenses_).items():
                    print(f"Category - {category} , Total - {total:.2f} ")
            elif initial_input == 4:
                update_expense_amount(expenses_, path)
            elif initial_input == 5:
                 delete_expense(expenses_, path)
            elif initial_input == 6:
                print(f"${total_expenses(expenses_):.2f}")
            else:
                print("Invalid number.")
       except ValueError:
            print("Invalid, enter a number between 0 and 6.")



