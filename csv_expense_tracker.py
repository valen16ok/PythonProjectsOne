# import csv
# from collections import defaultdict
#
# class InvalidAmountError(Exception):
#       pass
#
# # def load_expenses():
# #     expenses = []
# #     try:
# #         with open("expenses.csv", "r", newline="") as f:
# #                 reader = csv.reader(f)
# #                 next(reader)
# #                 for row in reader:
# #                     expenses.append({"description" : row[0],"amount" : float(row[1]),  "category" : row[2]})
# #
# #     except FileNotFoundError:
# #         pass
# #     return expenses
# #
# # def save_expenses(expenses):
# #     with open("expenses.csv", "w", newline="") as f:
# #         writer = csv.writer(f)
# #         writer.writerow(["description","amount","category"])
# #         for expense in expenses:
# #             writer.writerow([expense["description"],expense["amount"],expense["category"]])
# #
# # def total_expenses(expenses):
# #     total_ = 0
# #     for expense in expenses:
# #          total_ += expense['amount']
# #     return total_
# #
# # def spending_by_category(expenses):
# #     cate_dict = defaultdict(float)
# #     for expense in expenses:
# #         cate_dict[expense['category'].lower()] += expense['amount']
# #     return cate_dict
#
#
# def add_expense(expenses):
#     while True:
#             expense_description = input("Enter expense description: ")
#             expense_description = expense_description.lower()
#
#             while True:
#                     expense_amount = float(input("Enter expense amount: "))
#                     try:
#                         if expense_amount <= 0:
#                             print("Invalid amount")
#                             continue
#                     except ValueError:
#                         print("Invalid Amount")
#                         continue
#
#             expense_category = input("Enter expense category: ")
#             expense_category = expense_category.lower()
#
#             expenses.append({"description": expense_description, "amount" : expense_amount, "category" : expense_category})
#             save_expenses(expenses)
#
#             while True:
#                 cont_or_quit = input("Press c to continue, q to quit: ").lower()
#
#                 if cont_or_quit == 'q':
#                     save_expenses(expenses)
#                     return
#                 elif cont_or_quit == 'c':
#                     break
#                 else:
#                     print("Invalid input")
#
# def view_expenses(expenses):
#     for index,expense in enumerate(expenses):
#         print(f"{index + 1}. {expense['description']} - ${expense['amount']} - ({expense['category']})")
#
# def delete_expense(expenses):
#         while True:
#             try:
#                 exp_to_del = int(input("Enter the corresponding number of the expense you want to delete: "))
#
#                 if exp_to_del <= 0:
#                     print("Invalid input")
#                     continue
#                 elif exp_to_del > len(expenses):
#                     print("Expense not listed")
#                     continue
#                 else:
#                     del expenses[exp_to_del -1]
#                     print(f"Expense {exp_to_del} deleted successfully")
#                     while True:
#                         next_move = input("Press q to quit, c to continue: ")
#                         next_move = next_move.lower()
#                         if next_move == 'q':
#                             save_expenses(expenses)
#                             return
#                         elif next_move == 'c':
#                             break
#                         else:
#                             print("Invalid input, enter q to quit, or c to continue: ")
#                             continue
#
#             except ValueError:
#                 print("Invalid input, enter an integer")
#                 continue
#
# def update_expense_amount(expenses):
#     while True:
#         try:
#             exp_to_upd = int(input("Enter the corresponding number of the expense you want to update: "))
#             if exp_to_upd <= 0:
#                 print("Invalid input")
#                 continue
#             elif exp_to_upd > len(expenses):
#                 print("Expense not listed")
#                 continue
#             else:
#                 upd_expense_amount = float(input("Enter new amount: "))
#                 expenses[exp_to_upd - 1]['amount'] = upd_expense_amount
#                 print(f"Expense {exp_to_upd} updated successfully")
#                 while True:
#                     next_move = input("Press q to quit, c to continue: ")
#                     next_move = next_move.lower()
#                     if next_move == 'q':
#                         save_expenses(expenses)
#                         return
#                     elif next_move == 'c':
#                         break
#                     else:
#                         print("Invalid input, enter q to quit, or c to continue: ")
#                         continue
#         except ValueError:
#             print("Invalid, enter a number between 1 to 5.")
#
# if __name__ == "__main__":
#
#     expenses_ = load_expenses()
#     view_expenses(expenses_)
#
#     while True:
#         try:
#             initial_input = int(input("""Enter a number shown to perform corresponding action:
#                                 0. Quit
#                                 1. Add expense
#                                 2. View expenses
#                                 3. View expense by category
#                                 4. Update expense amount
#                                 5. Delete expense
#                                 6. View expense total
#                                 : """))
#             if initial_input == 0:
#                 break
#             elif initial_input == 1:
#                 add_expense(expenses_)
#             elif initial_input == 2:
#                 view_expenses(expenses_)
#             elif initial_input == 3:
#                 for category,total in spending_by_category(expenses_).items():
#                     print(f"Category - {category} , Total - {total:.2f} ")
#             elif initial_input == 4:
#                 update_expense_amount(expenses_)
#             elif initial_input == 5:
#                  delete_expense(expenses_)
#             elif initial_input == 6:
#                 print(f"${total_expenses(expenses_):.2f}")
#             else:
#                 print("Invalid number.")
#         except ValueError:
#             print("Invalid, enter a number between 0 and 6.")
#
