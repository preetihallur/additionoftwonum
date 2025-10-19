def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

# Get input from user
try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    print(f"{num1} + {num2} = {add(num1, num2)}")
    print(f"{num1} - {num2} = {subtract(num1, num2)}")

except ValueError:
    print("Please enter valid numbers.")
