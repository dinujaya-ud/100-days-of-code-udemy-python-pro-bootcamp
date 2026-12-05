# Range function with for loops

for number in range(1, 10):  # not include 10
    print(number)

print("\n")

for number in range(1, 11, 3): # step by 3
    print(number)

print("\n")
# sum of all numbers from 0 to 100

total = 0
for num in range(1, 101):
    total = total + num

print(total)