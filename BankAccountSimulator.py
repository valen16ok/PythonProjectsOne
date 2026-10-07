class InsufficientFundsError(Exception):
    pass

class NegativeDepositError(Exception):
    pass

class BankAccount:
    def __init__(self, owner, balance = 0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount < 0:
            raise NegativeDepositError("Invalid amount")
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError("Insufficient Funds")
        self.balance -= amount

acc = BankAccount("Ada")

# try:
#     acc.withdraw(1000)
# except InsufficientFundsError as e:
#     print(f"Withdrawal failed: {e}")
#
# print("Program continues normally")

while True:
    try:
        user_input = (
        int(input(""" 
        1. Deposit
        2. Withdraw 
        3. Check balance 
        4. Quit 
        : """)))

        if user_input == 1:
            while True:
                try:
                    user_input_2 = int(input("How much would you like to deposit?(press 0 to quit): $"))
                    if user_input_2 == 0:
                        break
                    try:
                        acc.deposit(user_input_2)
                        print("Deposit Successful")
                    except NegativeDepositError as e:
                        print(f"{e}")
                except ValueError:
                    print("Invalid input")

        elif user_input == 2:
            while True:
                try:
                    user_input_3 = int(input("How much would you like to withdraw?(Press 0 to quit): $"))
                    if user_input_3 == 0:
                        break
                    try:
                        acc.withdraw(user_input_3)
                        print("Withdrawal Successful")
                    except InsufficientFundsError as e:
                        print(f"{e}")
                except ValueError:
                    print("Invalid input")

        elif user_input == 3:
            print(f"Your balance - ${acc.balance}")

        elif user_input == 4:
            break

        else:
            continue
    except ValueError:
        print("Enter a number shown")