num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("1 add, 2 subtract, 3 multiply, 4 divide")
choice = input("Enter your choice: ")

match choice:
    case "1":
        print("The sum is:", round(num1 + num2, 2))

    case "2":
        print("The difference is:", round(num1 - num2, 2))

    case "3":
        print("The product is:", round(num1 * num2, 2))

    case "4":
        if num2 != 0:
            print("The division is:", round(num1 / num2, 2))
        else:
            print("Error: Division by zero is not allowed.")

    case _:
        print("Invalid choice. Please select a valid operation.")