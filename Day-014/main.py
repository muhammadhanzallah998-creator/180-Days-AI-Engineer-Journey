# Day 014 — AI Engineer Journey


# Mini Calculator
num1 = float(input("Enter the 1st number : "))
num2 = float(input("Enter the 2nd number : "))
operat = (input("Enter the operator ( + , - , * , / , % , ** , // ) : "))

if (operat == "+"):
    print( num1 + num2)
elif (operat == "-"):
    print( num1 - num2)
elif (operat == "*"):
    print( num1 * num2)
elif (operat == "/"):
    print( num1 / num2)
elif (operat == "%"):
    print( num1 % num2)
elif (operat == "**"):
    print( num1 ** num2)
elif (operat == "//"):
    print( num1 // num2)
else:
    print("INVALID OPERATOR")