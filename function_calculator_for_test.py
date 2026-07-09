def add(x,y):
    return (x+y)

def multiply(x,y):
    return (x*y)
def subtract(x,y):
    return(x-y)
def divide(x,y):
    try:
        return(x/y)
    except ZeroDivisionError:
        return "no dividing by zero😒😒😒😒😒😔😔😔😔"

try:
    num1=float(input("enter first number"))
    num2=float(input("enter your second number"))
    operation=input("what are you going to do +,-,÷,×")
    if operation=="+":
        print("the answer is:",add(num1,num2))
    elif operation=="-":
        print("the answer is:",subtract(num1,num2))
    elif operation=="×":
        print("the answer is:",multiply(num1,num2))
    elif operation=="÷":
        print("the answer is:",divide(num1,num2))
    else:
        print("invalid input or operater😔😔😔😔😔😔😔😔😔😔😔😔😔😔")
except ValueError:
    print("no enter an actual number😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡")