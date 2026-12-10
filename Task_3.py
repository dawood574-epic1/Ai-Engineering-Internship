a = float(input("Enter the first number: "))
operator = input("Enter an operation (+, -, *, %, **): ")
b = float(input("Enter the second number: "))

if operator == "+":
    print("Result:", a + b)
elif operator == "-":
    print("Result:", a - b)
elif operator == "*":
    print("Result:", a * b)
elif operator == "%":
    if b == 0:
        print("Cannot calculate a remainder with zero.")
    else:
        print("Result:", a % b)
elif operator == "**":
    print("Result:", a ** b)
else:
    print("Unknown operation.")