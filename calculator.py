# calculator.py
def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Division by zero is not allowed.")
    return a / b

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")

def main():
    print("Simple Python Calculator")
    print("Supported operations: +  -  *  /")
    print("Type 'q' at any prompt to quit.\n")

    while True:
        s = input("Enter first number (or 'q' to quit): ").strip()
        if s.lower() == 'q':
            break
        try:
            num1 = float(s)
        except ValueError:
            print("Invalid number. Try again.")
            continue

        op = input("Enter operation (+, -, *, /): ").strip()
        if op.lower() == 'q':
            break
        if op not in ('+', '-', '*', '/'):
            print("Invalid operation. Try again.")
            continue

        num2 = get_number("Enter second number: ")
        try:
            if op == '+':
                result = add(num1, num2)
            elif op == '-':
                result = subtract(num1, num2)
            elif op == '*':
                result = multiply(num1, num2)
            elif op == '/':
                result = divide(num1, num2)
            print("Result:", result, "\n")
        except ZeroDivisionError as e:
            print("Error:", e, "\n")

if __name__ == "__main__":
    main()
