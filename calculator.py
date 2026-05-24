num1 = input("Enter First Number: ")
operator = input("Enter Operator (+, -, *, /): ")
num2 = input("Enter Second Number: ")

if operator == "+":
    result = float(num1) + float(num2)
elif operator == "-":
    result = float(num1) - float(num2)
elif operator == "*":
    result = float(num1) * float(num2)
elif operator == "/":
    if float(num2) != 0:
        result = float(num1) / float(num2)
    else:
        result = "Error: Division by zero"
else:
    result = "Error: Invalid operator"
print("Result: ", result)