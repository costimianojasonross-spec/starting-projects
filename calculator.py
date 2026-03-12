first_number = float(input("First number: "))
operator = input("Operator (+, -, *, /): ")
second_number = float(input("Second number: "))

if operator == "+":
    print("Result:", first_number + second_number)

elif operator == "-":
    print("Result:", first_number - second_number)

elif operator == "*":
    print("Result:", first_number * second_number)

elif operator == "/":
    if second_number == 0:
        print("Error: Division by zero is not allowed.")
    else:
        print("Result:", first_number / second_number)

else:
    print("Invalid operator.")
