

marks = int(input("Enter marks: "))

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 35:
    print("Pass")
else:
    print("Fail")


# MPC = maths , physics , chemistery 
maths = 75
physics = 34
chemistery = 55
totalsubjects = 3


if maths <= 35 or physics <= 35 or chemistery <= 35:
    print(f"you markes\n maths:{maths},\n physics:{physics},\n chemistery:{chemistery}\n total {maths+physics+chemistery},\n percentage {(maths+physics+chemistery)/totalsubjects}% Fail")
else:
    print("Pass")    