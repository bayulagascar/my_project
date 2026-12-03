

























#Add
def add(n1, n2):
    """Addition of two numbers"""
    return n1 + n2
#Subtraction
def Sub(n1, n2):
    """Subtraction of two numbers"""
    return n1 - n2
#Multyply
def Mul(n1, n2):
    """Multiplication of two numbers"""
    return n1 *n2
#division
def Div(n1, n2):
    """Division of two numbers"""
    return n1 / n2
operation = {
    "+":add,
    "-":Sub, 
    "*":Mul,
    "/":Div
}
num1 = int(input("Enter first number "))
num2 = int(input("Enter second number "))
for each in operation:
    print(each)
operation_symbol = input("pick an operation from the symbol above ")
calc = operation[operation_symbol]
print(calc)
answer = calc(num1, num2)
print(answer)