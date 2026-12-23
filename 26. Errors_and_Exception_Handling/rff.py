# try 

# try:
#     # Code that may raise an exception
#     pass
# except ValueError:
#     # Code to handle ValueError
#     pass

# =========================================================

# try:
#     a = int(input("Enter the number1:~"))
#     b = int(input("Enter the number2:~"))
#     print(a/b)
# except ValueError:
#     print("Please enter a valid number")
# except ZeroDivisionError:
#     print("Zero can't be divided")
# except Exception as error:
#     print("Error:~", error)


# # Example ========================================================
# try:
#     age = 5
#     if age < 0:
#         raise ValueError("Age cannot be negative")
#     raise ZeroDivisionError("Aisehe")
# except Exception as error:
#     print(error)


def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("Amount must be positive")
    if amount > balance:
        raise ValueError("Insufficient balance")
    return balance - amount
try:
    remaining = withdraw(1000, 1500)
    print("Remaining balance:", remaining)
except ValueError as error:
    print(error)

    