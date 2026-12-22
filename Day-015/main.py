# Day 015 — AI Engineer Journey

# Range()
# nums = range(1,5)
# print(nums)

# Loops => repeat


# for loops

# for i in range(5):
#     print(i)

# for i in range(1,6):
#     print(i)

# for i in range(1,11):
#     if i % 2 == 0:
#         print(i)

# for i in range(2 , 11 ,2):
#     print(i)

# for num in range(1,11):
#     if num % 2 == 0:
#         print(num , "Odd")
#     else:
#         print(num, "Even")

# Task 1:Print numbers from 1 to 20 
# for i in range(1,11):
#     print(i)

# Task 2: Print Even numbers from 1 to 50
# for i in range(2,51,2):
#     print(i)

# Task 3: Print odd numbers from 1 to 100
# for i in range(1,100,2):
#     print(i)


# Task 4: Print 5 multiplication table.
# for i in range(1,11):
#     print(i * 5)

# Task 5: Calulate sum of num from 1 to 10
# num = 0 
# for i in range(1,11):
#     num = num + i 
#     print(num)

# Task 6: Make a list and print each num
# users = ["ali","bilal","sara"]
# for user in users:
#     print("Welcom",user)


# Mini Project Table Printer
print("")
print("Mini Project")
print("")
num = int(input("Enter number : "))

for i in range(1,11):
    res = num * i 
    print(num ," X ",i, " = " ,res)