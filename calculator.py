# Calculator

print("Level 1 Calculator")

while True:
    start = input('"Go" or "Stop": ')
    if start == "Go":
        pass
    elif start == "Stop":
        break
    
    num1 = float(input("Enter first number: "))
    op = input("Enter operator (+, -, *, /, %): ")
    num2 = float(input("Enter second number: "))

    if op == "+":
        print(f"Adding {num1} + {num2}: ", num1 + num2)
        continue
    elif op == "-":
        print(f"Subtract {num1} - {num2}: ", num1 - num2)
        continue
    elif op == "*":
        print(f"Multiple {num1} x {num2}: ", num1 * num2)
        continue
    elif op == "%":
        print(f"Modulus {num1} % {num2}: ", num1 % num2)
        continue
    elif op == "/":
        if num2 != 0:
            print(f"Divide {num1} / {num2}: ", num1 / num2)
            continue
        else:
            print("Error: Division by zero!")
            continue
    else:
        print("Invalid operator!")