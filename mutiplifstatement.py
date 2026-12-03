print("Welcome to roller coaster")
height = int(input("Please enter your height in cm "))
age = int(input("Enter your age "))
if height >= 120:
    print("you can ride along with us")
elif age >= 18:
        print("You are to pay $12")
elif age < 12:
    print("you are to pay $5 ")
else:
    print("you are to pay $7")
