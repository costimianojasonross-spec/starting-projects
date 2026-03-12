print("Simple Calculator")

while True:
    try:
        num1 = float(input("\nEnter first number: "))
        operator = input("Enter operator (+, -, *, /): ")
        num2 = float(input("Enter second number: "))

        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            if num2 == 0:
                print("Error: Cannot divide by zero.")
                continue
            result = num1 / num2
        else:
            print("Invalid operator.")
            continue

        print("Result:", result)

    except ValueError:
        print("Please enter valid numbers.")
        continue

    # Ask if user wants to continue
    again = input("\nDo you want to calculate again? (yes/no): ").lower()
    if again != "yes":
        print("Goodbye!")
        break
