"""
Simple Calculator
Basic calculator with addition, subtraction, multiplication, and division.
"""


def add(a, b):
    """Add two numbers."""
    return a + b


def subtract(a, b):
    """Subtract b from a."""
    return a - b


def multiply(a, b):
    """Multiply two numbers."""
    return a * b


def divide(a, b):
    """Divide a by b. Returns error if b is zero."""
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b


def calculator():
    """Run the calculator interactively."""
    print("=" * 40)
    print("       Welcome to Simple Calculator!")
    print("=" * 40)

    while True:
        print("\nAvailable operations:")
        print("  1. Addition (+)")
        print("  2. Subtraction (-)")
        print("  3. Multiplication (*)")
        print("  4. Division (/)")
        print("  5. Exit")
        print("-" * 40)

        choice = input("Choose operation (1-5): ")

        if choice == "5":
            print("\nThanks for using Simple Calculator! Goodbye!")
            break

        if choice not in ("1", "2", "3", "4"):
            print("Invalid choice. Please try again.")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter numbers only.")
            continue

        if choice == "1":
            result = add(num1, num2)
            symbol = "+"
        elif choice == "2":
            result = subtract(num1, num2)
            symbol = "-"
        elif choice == "3":
            result = multiply(num1, num2)
            symbol = "*"
        else:
            result = divide(num1, num2)
            symbol = "/"

        print(f"\n  {num1} {symbol} {num2} = {result}")


if __name__ == "__main__":
    calculator()
