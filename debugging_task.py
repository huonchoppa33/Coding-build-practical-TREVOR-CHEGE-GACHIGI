# Debugging Task
# This program asks for two numbers, adds them, and checks whether the total is even or odd.

# Convert both inputs to integers before performing addition.
first_number = int(input("Enter first number: "))
second_number = int(input("Enter second number: "))

# Calculate the sum.
total = first_number + second_number

# Check whether the total is even or odd.
if total % 2 == 0:
    print("The total is even.")
else:
    print("The total is odd.")
