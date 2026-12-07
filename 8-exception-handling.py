try:
    a = 10
    b = 0

    result = a / b
    print(result)

except ZeroDivisionError:
    print("Cannot divide by zero")

finally:
    print("Program completed")

# 
try:
    balance = 5000
    amount = int(input("Enter withdrawal amount: "))

    if amount > balance:
        raise ValueError("Insufficient balance")

    print("Remaining:", balance - amount)

except ValueError as error:
    print(error)    