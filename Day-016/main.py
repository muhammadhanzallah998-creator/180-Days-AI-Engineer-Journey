# Day 016 — AI Engineer Journey

# num = 1
# while num <= 10:
#     print(num * "*")
#     num += 1


# Example 4: Print odd numbers from 1 to 20
num = 1
tot =  0
while num <= 10:
    tot += num
    num += 1
print("Total : ",tot)


# Example 6: Multiplication table
num = int(input("Enter Num : "))
count =  1
while count <= 10:
    print(num," X ",count," = ", num*count)
    count += 1


# Example 3: User input until the user enters 0
num = int(input("Enter a num (0 to stop) : "))

while num != 0 :
    print("Your num is : ",num)
    num = int(input("Enter another num : "))

print("Program Ended")