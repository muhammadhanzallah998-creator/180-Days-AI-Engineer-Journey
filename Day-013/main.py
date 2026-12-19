# Day 013 — AI Engineer Journey

# Age Checker
print("")
age = int(input("Enter your age : "))

if (age >= 18 and age <=60):
    print("You are eligible")
else:
    print("Your are not eligible")

# Scholarship eligiblity
print("")
marks = int(input("Enter your marks : "))
income = int(input("Enter your income : "))

if (marks >= 60 and income <=50000):
    print("Scholarship approved")
else:
    print("Scholarship reject")

# Student Admission System
print("")
age = int(input("Enter your age : "))
marks = int(input("Enter your marks : "))

if(age <= 20 and marks >= 60):
    print("Admission aproved")
else:
    print("Admission reject")

# Acount Access System
print("")
print("======Create Account======")
print("")

name = input("Enter your name : ")
phn = input("Do you have a Phone? yes/no : ")
email = input("Do you have a Email? yes/no : ")

if (phn == "yes" or email=="yes"):
    print(f"Welcome {name}")
    print("Your account is created")
else:
    print(f"Sorry {name}")
    print("Your account is not craeted")
    print("please provide email or phone number")