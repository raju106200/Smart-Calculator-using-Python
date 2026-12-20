
import math

print("===== SMART CALCULATOR =====")

while True:

    print("\n1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Square")
    print("6. Square Root")
    print("7. Power")
    print("8. Percentage")
    print("9. Exit")

    choice = int(input("\nEnter your choice: "))

    if choice == 9:
        print("Thank you for using Smart Calculator!")
        break

    if choice == 1:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        print("Result =", a + b)

    elif choice == 2:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        print("Result =", a - b)

    elif choice == 3:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        print("Result =", a * b)

    elif choice == 4:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if b != 0:
            print("Result =", a / b)
        else:
            print("Cannot divide by zero!")

    elif choice == 5:
        a = float(input("Enter number: "))
        print("Square =", a ** 2)

    elif choice == 6:
        a = float(input("Enter number: "))

        if a >= 0:
            print("Square Root =", math.sqrt(a))
        else:
            print("Invalid number!")

    elif choice == 7:
        a = float(input("Enter base: "))
        b = float(input("Enter power: "))
        print("Result =", a ** b)

    elif choice == 8:
        a = float(input("Enter number: "))
        b = float(input("Enter percentage: "))
        print("Result =", a * b / 100)

    else:
        print("Invalid choice!")
