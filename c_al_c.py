#for add
def add(n1, n2):
    """Plusing of 2 numbers"""
    return n1 + n2

# for sub
def sub(n1, n2):
    """Subtraction of 2 numbers"""
    return n1 - n2

# for Multiplication
def Mul(n1, n2):
    """Multiplication of 2 numbers"""
    return n1 * n2

# for Division
def Div(n1, n2):
    """Division of 2 numbers"""
    return n1 / n2

def Sqr(n1, n2):
    """Square of 2 numbers"""
    return n1 ** n2
op_ra_ti_on = {
                "+":add,
                "-":sub,
                "*":Mul,
                "/":Div,
                "**":Sqr,
}
def calculator():
    numb1 = float(input("Enter number \n"))
    for sign in op_ra_ti_on:
        print(sign)
    should_continue = True
    while should_continue:
        op_ra_ti_on_symbol = input("Enter the operation to perform\n")
        numb2 = float(input("Enter the next number\n"))
        operation = op_ra_ti_on[op_ra_ti_on_symbol]
        #print(operation)
        calc = operation(n1=numb1,n2=numb2)
        print(f"{numb1} {op_ra_ti_on_symbol} {numb2} = {calc}")
        another_num = input(f"Type 'y' to continue with {calc} or 'n' to exit\n")
        if another_num == 'y':
            numb1 = calc
            should_continue
        else:
            should_continue = False
        if another_num == 'n':
            calculator()
calculator()