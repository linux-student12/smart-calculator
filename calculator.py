qscqwdc
history = []

print("===== SMART CALCULATOR =====")

while True:

    print("\n1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Percentage")
    print("8. Calculation History")
    print("9. Exit")

    choice = input("Choose operation: ")

    if choice == "9":
        print("Goodbye!")
        break

    elif choice == "8":
        print("\n===== CALCULATION HISTORY =====")

        if len(history) == 0:
            print("No calculations yet!")
        else:
            for item in history:
                print(item)

    elif choice in ["1", "2", "3", "4", "5", "6", "7"]:

        try:
            if choice == "6":
                num1 = float(input("Enter number: "))
                num2 = None
            else:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))

        except ValueError:
            print("Please enter valid numbers!")
            continue

        if choice == "1":
            result = num1 + num2
            history.append(f"{num1} + {num2} = {result}")

        elif choice == "2":
            result = num1 - num2
            history.append(f"{num1} - {num2} = {result}")

        elif choice == "3":
            result = num1 * num2
            history.append(f"{num1} * {num2} = {result}")

        elif choice == "4":
            if num2 == 0:
                print("Cannot divide by zero!")
                continue

            result = num1 / num2
            history.append(f"{num1} / {num2} = {result}")

        elif choice == "5":
            result = num1 ** num2
            history.append(f"{num1} ** {num2} = {result}")

        elif choice == "6":
            if num1 < 0:
                print("Cannot calculate square root of a negative number!")
                continue

            result = num1 ** 0.5
            history.append(f"Square root of {num1} = {result}")

        elif choice == "7":
            result = num1 * num2 / 100
            history.append(f"{num2}% of {num1} = {result}")

        print("Result:", result)

    else:
        print("Invalid choice!")

