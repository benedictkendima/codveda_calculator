def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        return "Error: Can't divide by zero"
    return a / b


a = float(input("Enter first number: "))
operator = input("Enter operator (+ - * /): ")
b = float(input("Enter second number: "))

if operator == "+":
    print(f"Result: {addition(a, b)}")
elif operator == "-":
    print(f"Result: {subtraction(a, b)}")
elif operator == "*":
    print(f"Result: {multiplication(a, b)}")
elif operator == "/":
    print(f"Result: {division(a, b)}")
else:
    print("Invalid operator")