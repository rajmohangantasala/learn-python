def calculate_salary(basic_salary, bonus):
    total = basic_salary + bonus
    return total

result = calculate_salary(50000, 10000)

print(result)



def calculate_total(price, quantity):
    return price * quantity

bill = calculate_total(100, 3)

print("Total:", bill)