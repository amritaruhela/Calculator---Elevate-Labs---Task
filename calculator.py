def add(a, b):
    """Returns the sum of two numbers."""
    return a + b


def subtract(a, b):
    """Returns the difference of two numbers."""
    return a - b


def multiply(a, b):
    """Returns the product of two numbers."""
    return a * b


def divide(a, b):
    """Returns the quotient of two numbers."""
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b


def display_menu():
    print("\n" + "=" * 35)
    print("      SIMPLE CLI CALCULATOR")
    print("=" * 35)
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exit")
    print("=" * 35)


def get_numbers():
    while True:
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            return num1, num2
        except ValueError:
            print("Invalid input! Please enter numeric values.")


def main():
    while True:
        display_menu()

        choice = input("Choose an option (1-5): ")

        if choice == "5":
            print("\nThank you for using the calculator.")
            break

        if choice not in ["1", "2", "3", "4"]:
            print("Invalid choice! Please select between 1 and 5.")
            continue

        num1, num2 = get_numbers()

        if choice == "1":
            result = add(num1, num2)
            operation = "+"

        elif choice == "2":
            result = subtract(num1, num2)
            operation = "-"

        elif choice == "3":
            result = multiply(num1, num2)
            operation = "*"

        else:
            result = divide(num1, num2)
            operation = "/"

        print(f"\nResult:")
        print(f"{num1} {operation} {num2} = {result}")


if __name__ == "__main__":
    main()