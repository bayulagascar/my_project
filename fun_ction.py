# def my_func():
#     result = 3*2
#     return result
# output = my_func()
# print(output)
def  format_name(f_name,l_name):
    if f_name == "" or l_name == "":
        return "Not a valid input"
    name = f_name
    sol= l_name
    return name, sol
first_name = input("enter ur first name: ").title()
last_name = input("enter your last name: ").title()
output = format_name(f_name=first_name, l_name=last_name)
print(*output)