# ==============================
# Professional Calculator v1.0
# Author: Pintu Singh
# ==============================

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error! Division by zero is not allowed."
    return a / b


print("=" * 40)
print("      PROFESSIONAL CALCULATOR")
print("=" * 40)

while True:
    try:
        print("\nChoose an Operation")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ")

        if choice == "5":
            print("\nThank you for using the calculator!")
            break

        if choice not in ["1", "2", "3", "4"]:
            print("Invalid choice! Please select between 1 and 5.")
            continue

        num1 = float(input("Enter First Number : "))
        num2 = float(input("Enter Second Number: "))

        if choice == "1":
            result = add(num1, num2)
            operation = "+"

        elif choice == "2":
            result = subtract(num1, num2)
            operation = "-"

        elif choice == "3":
            result = multiply(num1, num2)
            operation = "*"

        elif choice == "4":
            result = divide(num1, num2)
            operation = "/"

        print(f"\nResult: {num1} {operation} {num2} = {result}")

    except ValueError:
        print("\nInvalid Input! Please enter numbers only.")

print("=" * 40)