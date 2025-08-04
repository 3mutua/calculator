# Calculator X - Precision Arithmetic Tool

try:
    # Get validated user input
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
except ValueError:
    print("Invalid input! Please enter valid numbers.")
    exit()

# Core arithmetic operations
sum_result = num1 + num2
difference_result = num1 - num2
product_result = num1 * num2

# Safe division implementation
if num2 != 0:
    quotient_result = num1 / num2
else:
    quotient_result = "Undefined (cannot divide by zero)"

# Display professional results
print("\nCalculator X Results:")
print(f"Sum: {sum_result}")          # ➕
print(f"Difference: {difference_result}")  # ➖
print(f"Product: {product_result}")    # ✖️
print(f"Quotient: {quotient_result}")   # ➗