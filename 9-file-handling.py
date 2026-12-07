with open("students.txt", "r") as file:
    data = file.read()
print(data)    

with open("students.txt", "w") as file:
    file.write("Raj\n")
    file.write("Ram\n")

with open("students.txt", "r") as file:
    data = file.read()

print(data)


# 

with open("students.txt", "w") as file:
    file.write("Rahul\n")
    file.write("Priya\n")

with open("students.txt", "r") as file:
    print(file.read())