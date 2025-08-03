num1 = float(input("Enter the first number: "))
op = input("Enter an operator (+, -, *, /): ")
num2 = float(input("Enter the second number: "))

if op == '+':
    result = num1 + num2
elif op == '-':
    result = num1 - num2
elif op == '*':
    result = num1 * num2
elif op == '/':
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Error: invalid operator"
else:
    result = "Error: invalid operator"

print("Result:", result)    