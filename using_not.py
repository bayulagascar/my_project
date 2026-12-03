#height = int (input())
#weight = int (input())
#if not height == 172:
#    print ("we are glad to see you")
#else:
#    print("work on ur height or weight")
#x = 10
#y = 10
#print (x is y)
x = 1000
y = 1000
print(x is y)
age = int(input("what your age: "))
id_card = True
if age >= 18:
    if id_card == True:
        print("you can have ur seat")
        if id_card == True and age == 18:
            print("the program is for you")
        else:
            print ("age above and below are not invited")
    else:
        print("ur id card is required")
else:
    print("you are not qualify")

