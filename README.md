# learn-python
learn python code



# Python Programming – Student Teaching Curriculum

**Level:** Beginner to Intermediate  
**Duration:** 40–45 Hours  
**Audience:** College students and complete beginners  
**Goal:** Build Python programming foundations for Backend Development, Machine Learning and Generative AI.

---

# 1. Course Objectives

By the end of this course, students will be able to:

- Understand Python programming fundamentals.
- Write Python programs independently.
- Work with variables and data structures.
- Use conditions, loops and functions.
- Handle files and exceptions.
- Understand Object-Oriented Programming.
- Work with JSON and APIs.
- Build practical Python projects.
- Prepare for learning Generative AI.

---

# 2. Complete Python Syllabus

| Module | Topics | Hours |
|---|---|---:|
| 1 | Introduction to Python | 2 |
| 2 | Variables and Data Types | 3 |
| 3 | Operators | 3 |
| 4 | Conditional Statements | 3 |
| 5 | Loops | 4 |
| 6 | Data Structures | 5 |
| 7 | Strings | 2 |
| 8 | Functions | 3 |
| 9 | Comprehensions | 2 |
| 10 | Exception Handling | 2 |
| 11 | File Handling | 3 |
| 12 | Object-Oriented Programming | 4 |
| 13 | Advanced Python Basics | 3 |
| 14 | Final Project | 4 |

---

# MODULE 1: Introduction to Python

## Topics

- What is Python?
- History of Python.
- Why Python?
- Features of Python.
- Where Python is used.
- Python installation.
- VS Code setup.
- Python interpreter.
- First Python program.

## Where is Python used?

- Artificial Intelligence
- Machine Learning
- Web Development
- Automation
- Data Science
- Generative AI

## Example 1: Hello World

```python
print("Hello Students!")
print("Welcome to Python Programming")
```

Output:

```text
Hello Students!
Welcome to Python Programming
```

## Example 2: Print Student Details

```python
print("Name: Rahul")
print("College: ABC College")
print("Course: B.Tech")
print("Department: Computer Science")
```

## Practice Tasks

1. Print your name.
2. Print your college name.
3. Print your favourite subject.
4. Print a simple introduction using five print statements.

---

# MODULE 2: Variables and Data Types

## Topics

- What is a variable?
- Variable naming rules.
- Integer (`int`)
- Float (`float`)
- String (`str`)
- Boolean (`bool`)
- None (`NoneType`)
- Type checking.
- Type conversion.
- User input.

## Example 1: Variables

```python
name = "Rahul"
age = 20
marks = 85.5
is_passed = True

print(name)
print(age)
print(marks)
print(is_passed)
```

Output:

```text
Rahul
20
85.5
True
```

## Example 2: Check Data Types

```python
name = "Rahul"
age = 20
salary = 25000.50
is_student = True

print(type(name))
print(type(age))
print(type(salary))
print(type(is_student))
```

## Example 3: User Input

```python
name = input("Enter your name: ")
age = int(input("Enter your age: "))

print("My name is", name)
print("My age is", age)
```

## Example 4: Type Conversion

```python
a = "100"
b = int(a)

print(b + 50)
```

Output:

```text
150
```

## Practice Tasks

1. Create variables for student name, age and marks.
2. Accept two numbers from the user and calculate their sum.
3. Convert a string number into an integer.
4. Calculate the average of three subject marks.

---

# MODULE 3: Operators

## Topics

- Arithmetic operators
- Comparison operators
- Logical operators
- Assignment operators
- Membership operators
- Identity operators

## Example 1: Arithmetic Operators

```python
a = 20
b = 10

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a % b)
```

## Example 2: Comparison Operators

```python
a = 20
b = 10

print(a > b)
print(a < b)
print(a == b)
print(a != b)
```

## Example 3: Logical Operators

```python
age = 22
has_id = True

if age >= 18 and has_id:
    print("Eligible")
else:
    print("Not Eligible")
```

## Real-Time Example: Shopping Bill

```python
price = 1000
quantity = 3
discount = 200

total = price * quantity
final_amount = total - discount

print("Total:", total)
print("Final Bill:", final_amount)
```

Output:

```text
Total: 3000
Final Bill: 2800
```

## Practice Tasks

1. Create a calculator using arithmetic operators.
2. Check whether a number is greater than 100.
3. Check whether a person is eligible to vote.
4. Calculate a shopping bill with a discount.

---

# MODULE 4: Conditional Statements

## Topics

- if statement
- if-else
- if-elif-else
- Nested if
- Multiple conditions

## Example 1: Pass or Fail

```python
marks = 75

if marks >= 35:
    print("Pass")
else:
    print("Fail")
```

## Example 2: Student Grade Calculator

```python
marks = int(input("Enter marks: "))

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
elif marks >= 35:
    print("Pass")
else:
    print("Fail")
```

## Example 3: Voting Eligibility

```python
age = int(input("Enter your age: "))

if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible")
```

## Practice Tasks

1. Check positive or negative number.
2. Find the largest of three numbers.
3. Check even or odd.
4. Build a student grade calculator.
5. Build a simple login validation program.

---

# MODULE 5: Loops

## Topics

- What are loops?
- for loop
- while loop
- range()
- break
- continue
- pass
- Nested loops

## Example 1: For Loop

```python
for i in range(1, 11):
    print(i)
```

## Example 2: While Loop

```python
i = 1

while i <= 5:
    print(i)
    i += 1
```

## Example 3: Multiplication Table

```python
number = 5

for i in range(1, 11):
    print(number, "x", i, "=", number * i)
```

## Example 4: Break

```python
for i in range(1, 10):

    if i == 5:
        break

    print(i)
```

## Example 5: Continue

```python
for i in range(1, 6):

    if i == 3:
        continue

    print(i)
```

## Real-Time Example: PIN Verification

```python
correct_pin = "1234"

while True:

    pin = input("Enter PIN: ")

    if pin == correct_pin:
        print("Login Successful")
        break
    else:
        print("Wrong PIN")
```

*This is a basic classroom example, not a secure real-world authentication system.*

## Practice Tasks

1. Print numbers from 1 to 100.
2. Print even numbers from 1 to 50.
3. Print multiplication tables.
4. Calculate the sum of numbers from 1 to 100.
5. Find the factorial of a number.
6. Reverse a number.

---

# MODULE 6: Data Structures

## Topics

- List
- Tuple
- Set
- Dictionary
- Indexing
- Slicing
- Adding and removing elements
- Updating elements
- Iterating collections

## 6.1 List

A list stores multiple values.

Real-time example: Shopping items.

```python
items = ["Rice", "Milk", "Bread"]

print(items)

items.append("Eggs")

print(items)

items.remove("Milk")

print(items)
```

Important methods:

- append()
- insert()
- remove()
- pop()
- sort()
- reverse()
- len()

## 6.2 Tuple

A tuple stores ordered values that cannot be changed after creation.

```python
coordinates = (17.4, 78.4)

print(coordinates)
print(coordinates[0])
```

## 6.3 Set

A set stores unique values.

```python
numbers = {10, 20, 30, 10, 20}

print(numbers)
```

Duplicate values are automatically removed.

## 6.4 Dictionary

A dictionary stores data in key-value pairs.

Real-time example: Student information.

```python
student = {
    "name": "Rahul",
    "age": 20,
    "marks": 90
}

print(student["name"])

student["marks"] = 95

print(student)
```

Important methods:

- keys()
- values()
- items()
- get()
- update()
- pop()

## Practice Tasks

1. Create a list of five student names.
2. Add and remove elements from a list.
3. Remove duplicate values using a set.
4. Create an employee dictionary.
5. Update student marks in a dictionary.
6. Iterate through a dictionary.

---

# MODULE 7: Strings

## Topics

- String creation
- String indexing
- String slicing
- String methods
- String formatting
- f-strings

## Example 1: String Methods

```python
message = "Hello Python"

print(message.upper())
print(message.lower())
print(message.title())
print(message.replace("Python", "Students"))
print(len(message))
```

## Example 2: String Slicing

```python
name = "Programming"

print(name[0])
print(name[0:5])
print(name[-1])
```

## Example 3: f-string

```python
name = "Rahul"
age = 20

print(f"My name is {name} and my age is {age}")
```

## Practice Tasks

1. Convert a name into uppercase.
2. Count characters in a sentence.
3. Reverse a string.
4. Check whether a word is a palindrome.
5. Check whether an email contains @.

---

# MODULE 8: Functions

## Topics

- What is a function?
- Creating functions.
- Calling functions.
- Parameters and arguments.
- Return statement.
- Default arguments.
- Keyword arguments.
- Lambda functions.
- Variable scope.

## Example 1: Simple Function

```python
def greet():
    print("Welcome to Python")

greet()
```

## Example 2: Function with Parameters

```python
def add(a, b):
    return a + b

result = add(10, 20)

print(result)
```

## Example 3: Default Arguments

```python
def greet(name="Student"):
    print("Hello", name)

greet()
greet("Rahul")
```

## Example 4: Lambda Function

```python
square = lambda number: number * number

print(square(5))
```

Output:

```text
25
```

## Practice Tasks

1. Create a function to add two numbers.
2. Create a function to calculate factorial.
3. Create a function to check even or odd.
4. Create a function to calculate student average.
5. Create a function to calculate employee salary.

---

# MODULE 9: Comprehensions

## Topics

- List comprehension
- Conditional list comprehension
- Dictionary comprehension

## Example 1: List Comprehension

```python
numbers = [1, 2, 3, 4, 5]

squares = [number ** 2 for number in numbers]

print(squares)
```

## Example 2: Even Numbers

```python
numbers = [1, 2, 3, 4, 5, 6]

even_numbers = [
    number for number in numbers
    if number % 2 == 0
]

print(even_numbers)
```

## Example 3: Dictionary Comprehension

```python
numbers = [1, 2, 3, 4]

squares = {
    number: number ** 2
    for number in numbers
}

print(squares)
```

## Practice Tasks

1. Create squares of numbers.
2. Filter even numbers.
3. Convert student names to uppercase.
4. Create a dictionary of numbers and their squares.

---

# MODULE 10: Exception Handling

## Topics

- What is an exception?
- Common Python errors.
- try
- except
- else
- finally
- raise

## Example 1: Division by Zero

```python
try:

    a = 10
    b = 0

    result = a / b

    print(result)

except ZeroDivisionError:

    print("Cannot divide by zero")

finally:

    print("Program completed")
```

## Example 2: Multiple Exceptions

```python
try:

    number = int(input("Enter a number: "))

    result = 100 / number

    print(result)

except ValueError:

    print("Enter a valid number")

except ZeroDivisionError:

    print("Cannot divide by zero")
```

## Example 3: Raise Exception

```python
age = -5

if age < 0:
    raise ValueError("Age cannot be negative")
```

## Practice Tasks

1. Handle division by zero.
2. Handle invalid user input.
3. Handle missing files.
4. Raise an error for negative age.

---

# MODULE 11: File Handling

## Topics

- What is file handling?
- Opening files.
- Reading files.
- Writing files.
- Appending files.
- File modes.
- TXT files.
- JSON files.
- CSV files.

## Example 1: Write a File

```python
with open("students.txt", "w") as file:

    file.write("Rahul\n")
    file.write("Priya\n")

print("File created successfully")
```

## Example 2: Read a File

```python
with open("students.txt", "r") as file:

    content = file.read()

    print(content)
```

## Example 3: Append a File

```python
with open("students.txt", "a") as file:

    file.write("Ram\n")
```

## Example 4: JSON File

```python
import json

student = {
    "name": "Rahul",
    "marks": 90
}

with open("student.json", "w") as file:

    json.dump(student, file, indent=4)

with open("student.json", "r") as file:

    data = json.load(file)

print(data)
```

## Practice Tasks

1. Create a text file.
2. Write student names into a file.
3. Read and display file contents.
4. Save employee information in JSON.
5. Read student information from JSON.
6. Create a CSV file with student marks.

---

# MODULE 12: Object-Oriented Programming (OOP)

## Topics

- What is OOP?
- Class
- Object
- Constructor
- Instance variables
- Methods
- Inheritance
- Encapsulation
- Polymorphism

## Example 1: Class and Object

```python
class Student:

    def __init__(self, name, marks):

        self.name = name
        self.marks = marks

    def display(self):

        print("Name:", self.name)
        print("Marks:", self.marks)


student1 = Student("Rahul", 90)

student1.display()
```

## Example 2: Inheritance

```python
class Animal:

    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):

    def bark(self):
        print("Dog barks")


dog = Dog()

dog.sound()
dog.bark()
```

## Example 3: Polymorphism

```python
class Dog:

    def sound(self):
        print("Bark")


class Cat:

    def sound(self):
        print("Meow")


animals = [Dog(), Cat()]

for animal in animals:
    animal.sound()
```

## Practice Tasks

1. Create an Employee class.
2. Create a BankAccount class.
3. Implement deposit and withdrawal methods.
4. Create an Animal parent class.
5. Implement inheritance using Student and Person classes.

---

# MODULE 13: Advanced Python Foundations

## Topics

- Modules
- Packages
- Import statements
- pip
- Virtual environments
- Iterators
- Generators
- Decorators
- Async and Await

## Example 1: Modules

```python
import math

print(math.sqrt(25))
print(math.pi)
```

## Example 2: Create Your Own Module

Create a file named `calculator.py`.

```python
def add(a, b):
    return a + b
```

Create another file named `main.py`.

```python
import calculator

result = calculator.add(10, 20)

print(result)
```

## Example 3: Generator

```python
def generate_numbers():

    yield 1
    yield 2
    yield 3


for number in generate_numbers():

    print(number)
```

## Example 4: Async and Await

```python
import asyncio

async def get_data():

    print("Fetching data...")

    await asyncio.sleep(2)

    print("Data received")


asyncio.run(get_data())
```

## Practice Tasks

1. Create a calculator module.
2. Import your own module.
3. Create a generator for numbers.
4. Create a simple asynchronous function.
5. Create and activate a virtual environment.

---

# 14. Student Projects

## Project 1: Calculator Application

**Level:** Beginner

Features:

- Addition
- Subtraction
- Multiplication
- Division
- User input
- Error handling

Concepts:

- Variables
- Operators
- Conditions
- Functions

## Project 2: Student Management System

**Level:** Intermediate

Features:

- Add student.
- View students.
- Search student.
- Update student.
- Delete student.
- Save student details in JSON.

Concepts:

- Lists
- Dictionaries
- Functions
- Loops
- JSON
- Exception handling

## Project 3: Weather Application

**Level:** Intermediate

Features:

- Accept city name.
- Call weather API.
- Display temperature.
- Display weather conditions.
- Handle invalid city names.
- Handle API errors.

Concepts:

- API requests
- JSON
- Functions
- Exception handling

---

# 15. Suggested Teaching Methodology

| Activity | Duration |
|---|---:|
| Explain the concept | 15 minutes |
| Live coding | 20 minutes |
| Student practice | 20 minutes |
| Mini challenge | 15 minutes |

For every topic:

1. Explain the concept in simple English.
2. Give one real-world example.
3. Write code and explain each line.
4. Show expected output.
5. Ask students to modify the code.
6. Give independent practice tasks.

---

# 16. Free Learning Resources

| Resource | Link |
|---|---|
| Programiz | https://www.programiz.com/python-programming |
| W3Schools | https://www.w3schools.com/python/ |
| Online Python | https://www.online-python.com/ |
| Python Tutor | https://pythontutor.com/ |
| Learn Python | https://www.learnpython.org/ |
| Google Colab | https://colab.research.google.com/ |

---

# 17. Python to Generative AI Learning Roadmap

After completing Python fundamentals, students can move to:

1. NumPy
2. Pandas
3. API integration
4. SQL and MongoDB basics
5. Machine Learning fundamentals
6. Generative AI concepts
7. LLMs and Prompt Engineering
8. Embeddings
9. Vector Databases
10. RAG applications
11. AI Agents
12. LangChain
13. LangGraph
14. Real-time AI projects

**Important:** Students should be comfortable with functions, dictionaries, files, JSON and APIs before starting RAG and AI Agents.

---

# 18. Student Assessment

| Assessment | Weight |
|---|---:|
| Weekly coding exercises | 20% |
| Topic-wise challenges | 20% |
| Practical project | 40% |
| Final project demonstration | 20% |

## Final Instructor Checklist

- [ ] Students can write Python programs independently.
- [ ] Students understand variables and data types.
- [ ] Students can use conditions and loops.
- [ ] Students understand lists, tuples, sets and dictionaries.
- [ ] Students can create and call functions.
- [ ] Students can handle exceptions.
- [ ] Students can read and write files.
- [ ] Students understand basic OOP.
- [ ] Students can work with JSON.
- [ ] Students can complete a Python mini project.

---

## Course Outcome

Students will gain a practical foundation in Python programming and become ready to learn APIs, databases, Machine Learning and Generative AI.
