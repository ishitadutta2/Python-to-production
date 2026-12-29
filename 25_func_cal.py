#calculator(a, b, op): handle + - * /, including division by zero.

def calculator(a,b,op):
    if op == "+":
        return a+b
    elif op == "-":
        return a-b
    elif op == "*":
        return a*b
    elif op == "/":
        if b == 0:
            return "Cannot divide by zero"
        return a/b
    elif op == "**":
        return a**b
    else:
        "Invalid operation!!!"

a = float(input("Enter 1st number : "))
b = float(input("Enter 2nd number : "))

op = input("Enter op : ")

print("Result =", calculator(a, b, op))