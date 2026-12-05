#Build a Payment Management System
'''Create a Python program that simulates a payment system using all four OOP concepts.
Requirements
A. Abstraction

Create an abstract class called Payment using Python's ABC module.

It must contain:

- An abstract method process_payment(amount).

B. Inheritance

Create three child classes:
- UPIPayment
- CardPayment
- CashPayment
All three must inherit from Payment.

C. Polymorphism

Each child class must implement process_payment() differently.

Example:
- UPI: Display UPI payment successful.
- Card: Display card payment successful.
- Cash: Display cash payment successful.
D. Encapsulation

Create a BankAccount class containing:
- Private balance attribute.
- Deposit method.
- Withdraw method.
- Getter for balance.
Prevent withdrawals that exceed the available balance.
Expected program behaviour
Your program should:
1. Create a bank account.
2. Deposit money.
3. Display the available balance.
4. Allow the user to select a payment method.
5. Process the payment using the selected class.
6. Update the balance.
7. Display the final balance.
Additional requirements
- Use constructors (__init__).
- Use super() where appropriate.
- Use method overriding.
- Handle invalid amounts.
- Keep your code organised into separate classes.
- Do not copy an existing solution. Write it yourself.
Folder structure:'''


from abc import ABC, abstractmethod


class Payment(ABC):
    def __init__(self, account):
        self.account = account

    @abstractmethod
    def process_payment(self, amount):
        pass


class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("INVALID AMOUNT")
            return False

        self.__balance += amount
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("INVALID AMOUNT")
            return False

        if amount > self.__balance:
            print("INSUFFICIENT BALANCE")
            return False

        self.__balance -= amount
        return True

    def get_balance(self):
        return self.__balance


class UPIPayment(Payment):
    def process_payment(self, amount):
        if self.account.withdraw(amount):
            print(f"UPI payment successful: Rs. {amount}")
        else:
            print("UPI payment failed!")


class CardPayment(Payment):
    def process_payment(self, amount):
        if self.account.withdraw(amount):
            print(f"Card payment successful: Rs. {amount}")
        else:
            print("Card payment failed!")


class CashPayment(Payment):
    def process_payment(self, amount):
        if self.account.withdraw(amount):
            print(f"Cash payment successful: Rs. {amount}")
        else:
            print("Cash payment failed!")


acc1 = BankAccount(10000)

acc1.deposit(2000)

print("INITIAL BALANCE:", acc1.get_balance())

while True:
    print("\n----- PAYMENT MENU -----")
    print("1. UPI Payment")
    print("2. Card Payment")
    print("3. Cash Payment")
    print("4. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 4:
            print("Thank you for using our payment system!")
            break

        if choice not in [1, 2, 3]:
            print("INVALID CHOICE!")
            continue

        amount = float(input("Enter payment amount: "))

        if choice == 1:
            payment = UPIPayment(acc1)

        elif choice == 2:
            payment = CardPayment(acc1)

        else:
            payment = CashPayment(acc1)

        payment.process_payment(amount)

        print("CURRENT BALANCE:", acc1.get_balance())

    except ValueError:
        print("Please enter a valid number!")

    
