print("Check for Leap year")
year = int(input("Enter your year "))
if year % 4 == 0:
    if year % 100 == 0:
        if year % 400 == 0:
            print("Leap year")
        else:
            print("Not leap")
    else:
        print("Leap year")
else:
    print("Not leap")
