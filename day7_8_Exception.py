# | Component                | Purpose                                          |
# | -------------------------| ------------------------------------------------ |
# | `__init__(self, *args)`  | Initializes exception with message/args          | called by e default returns args ;hold args , __str()__ , __repr()__
# | `args (Tuple)`= e.args   |	Tuple of values passed (e.g. ('message',))      | called by  e.args
# | `__str__(self)`          | Returns message for `print(e)`                   | called by str(e)
# | `__repr__(self)`         | For internal/debug display (e.g., logs, console) | called by repr(e) like "Exception("msg")
# | `Inheritance` | Allows creating custom exceptions                |

# e.args → ('message',)
# print(e)         # calls str(e) → internally calls __str__()
# print(e.args[0]) # direct access to first value

# If you don’t override __str__() in your custom exception then :
# str(e) → calls the base Exception.__str__()
# Which returns:
# return str(self.args[0]) if len(self.args) == 1 else str(self.args) //str(e) ≈ e.args[0]

# If you define __str__(self) in your own class:
# Then str(e) will return your custom message, not just args[0].

# repr(e) returns like ExceptionClassName('message')
# return f"{self.__class__.__name__}{self.args}"


# | Case                                        | What `repr(e)` prints                                      |
# | ------------------------------------------- | ---------------------------------------------------------- |
# | Built-in Exception                          | `Exception('message')`                                     |
# | Custom Exception with no `__repr__()`       | `YourCustomError('message')` ✔️ Includes actual class name |
# | Custom Exception with your own `__repr__()` | Whatever string you define in that method                  |


# Custom Exception
class InsufficientBalanceError(Exception):
    def __init__(self, message="Balance is not enough to withdraw!"):
        super().__init__(message)

# Base Class
class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited ₹{amount}. New balance: ₹{self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientBalanceError()
        self.balance -= amount
        print(f"Withdrew ₹{amount}. New balance: ₹{self.balance}")

    def show_balance(self):
        print(f"{self.account_holder}'s Balance: ₹{self.balance}")

# Child Class
class SavingsAccount(BankAccount):
    def __init__(self, account_holder, balance, interest_rate):
        super().__init__(account_holder, balance)  # Call parent constructor
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.balance * (self.interest_rate / 100)
        self.balance += interest
        print(f"Interest ₹{interest:.2f} added. New balance: ₹{self.balance:.2f}")

# Main execution
try:
    acc = SavingsAccount("Bhagavan", 1000, 5.0)
    acc.show_balance()

    acc.deposit(500)
    acc.withdraw(300)

    acc.add_interest()

    acc.withdraw(1500)  # Will raise our custom exception

except InsufficientBalanceError as e:
    print("❌ Error:", e)
