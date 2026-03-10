a = int(input("enter first number :"))
b = int(input("enter second number :"))
operation = input("enter operation (+, -, *, /) :")

def calculator(a, b, operation):
    if (operation == "+"):
        print(a + b)
    elif (operation == "-"):
        print(a - b)
    elif (operation == "*"):
        print(a * b)
    elif (operation == "/"):
        print(a / b)
    else:
        print("invalid operation")
        return None 

calculator(a, b, operation)