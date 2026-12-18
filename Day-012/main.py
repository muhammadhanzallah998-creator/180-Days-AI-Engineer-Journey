# Day 012 — AI Engineer Journey

# condition statements

# if condition:
# code runs when condition is True

# age = int(input("Enter your age : "))
# if(age >= 18):
#     print("You are eligible for vote")


# if / else condition:

# age = int(input("Enter your age : "))
# if(age >= 18):
#     print("Adult")
# else:
#     print("Minor")



# if /else /elif condition:

# Students grades Calculator
# marks = int(input("Enter Your Marks : "))
# message = "Your grade is : "
# if(marks >= 90):
#     print(message,"A+")
# elif(marks >=80):
#     print(message,"A")
# elif(marks >=70):
#     print(message,"B")
# elif(marks >=60):
#     print(message,"C")
# elif(marks >=50):
#     print(message,"D")
# else:
#     print("Fail")


# Real-world example: Login system
# username = "admin"
# password ="123456"

# if (username == "admin" and password =="123456" ):
#     print("login successful")
# else:
#     print("Invalid Username or Password")


# ATM System
balance = 10000

print("Welcome to Python ATM")
print("1. Check Balance")
print("2. Withdraw Money")

choice = int(input("Choose an option: "))

if choice == 1:
    print("Your balance is:", balance)

elif choice == 2:
    amount = int(input("Enter withdrawal amount: "))

    if amount <= 0:
        print("Invalid amount")

    elif amount <= balance:
        balance = balance - amount
        print("Withdrawal successful!")
        print("Remaining balance:", balance)

    else:
        print("Insufficient balance")

else:
    print("Invalid option")