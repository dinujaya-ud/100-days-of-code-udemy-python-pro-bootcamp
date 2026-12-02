print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))

if height >= 120:
    print("You can ride the rollercoaster")
    age = int(input("What is your age? "))
    if age <= 12:
        print("Please pay $5")
    elif age <= 18:     # elif start work only above if condition is false
        print("Please pay $7")
    else:
        print("Please pay $10")
else:
    print("You can't ride the rollercoaster")
