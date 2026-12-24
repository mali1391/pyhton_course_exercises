class InsufficientBalanceError(Exception):
    pass

class InvalidTransactionAmountError(Exception):
    pass

class DailyWithdrawalLimitError(Exception):
    pass

class ATMSimulation:
    def __init__(self):
        self.balance = 1000
        self.daily_limit = 500
        self.withdrawn_today = 0

    def check_balance(self):
        print(f"Your balance is: {self.balance}$")

    def deposit(self, amount):

        if amount <= 0:
            raise InvalidTransactionAmountError("Deposit amount must be greater than zero.")

        self.balance += amount
        print(f"{amount}$ deposited successfully.")

    def withdraw(self, amount):

        if amount <= 0:
            raise InvalidTransactionAmountError("Withdrawal amount must be greater than zero.")

        if amount > self.balance:
            raise InsufficientBalanceError("You don't have enough money.")

        if self.withdrawn_today + amount > self.daily_limit:
            raise DailyWithdrawalLimitError("You have exceeded your daily withdrawal limit of $500.")

        self.balance -= amount
        self.withdrawn_today += amount

        print(f"{amount}$ withdrawn successfully.")

def exhibit():
    while True:
            
            print("1. check balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Exit")

            try:
                type_of_use = int(input("welcome !! what is your choice: "))
                atm = ATMSimulation()

                if type_of_use == 1:
                    atm.check_balance()

                elif type_of_use == 2:
                    amount = float(input("Enter deposit amount: "))
                    atm.deposit(amount)

                elif type_of_use == 3:
                    amount = float(input("Enter withdraw amount: "))
                    atm.withdraw(amount)

                elif type_of_use == 4:
                    print("you will get your card")
                    break

                else:
                    print("Invalid menu selection. Please choose 1-4.")
        
            except ValueError:
                print("Error: Please enter a valid number.")

            except InsufficientBalanceError as e:
                print(f"Error: {e}")

            except InvalidTransactionAmountError as e:
                print(f"Error: {e}")

            except DailyWithdrawalLimitError as e:
                print(f"Error: {e}")

            except Exception as e:
                print(f"Unexpected error: {e}")

exhibit()