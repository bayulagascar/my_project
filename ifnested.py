print("Welcome to roller coaster")
height = int(input("Please enter your height in cm "))
age = int(input("Enter your age "))
if height >= 120:
    print("can ride")
    if age > 18:
        print("You are to pay $12")
    else:
        print("You are to pay $7")
else:
    print("can not ride")