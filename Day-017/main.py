# Day 017 — AI Engineer Journey

# break / continue statementc

for i in range(1,51):
    if(i == 21):
        continue
    if(i == 24):
        continue
    if(i == 28):
        break
    if(i % 3 == 0):
        print(i)

print("Lopp Ended")
print('')

# Print all odd numbers from 1 - 20 and stop at 10 c

for i in range(1,20):
    if(i == 11):
        break
    if(i % 2 != 0):
        print(i)
print('')

# Table of 57c

for  i in range(1000):
    if(i==0):
        continue
    if(i==228):
        continue
    if(i==228):
        continue
    if( i == 571):
        break
    if( i % 57 == 0 ):
        print(i)