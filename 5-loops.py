students = ["Raj", "Ram", "John", "Sam"]

for student in students:
    print(f'name {student}')


# List
students = ["Raj", "Ram", "John"]

students.append("Sam")

students.remove("Ram")

print(students)
print(students[0])



for i in range(1, 11):
    print(i)




correct_pin = "1234"

while True:
    pin = input("Enter PIN: ")

    if pin == correct_pin:
        print("Login Successful")
        break
    else:
        print("Wrong PIN")