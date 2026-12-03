def my_function():
    result = 3 * 2
    return result
output = my_function()
total = output - 2
print(total)

#function with Output
def format_name(f_name, l_name):
    if f_name == "" or l_name == "":
        return "Enter a valid name!"
    f_name = f_name.title()
    l_name = l_name.title()
    return f"{f_name} {l_name}"
formated_string = format_name(input("Enter first name\n"), input("Enter last name\n"))
print(formated_string)

#cart_items = sum[5000, 3000, 7500, 2500]
#total = 0
#for price in cart_items:
#    total = total + price
#print(total)
#
#customers = 50
#orders_per_customer = 3
#total_orders = customers * orders_per_customer
#print(total_orders)
