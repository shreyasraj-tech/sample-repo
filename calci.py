def calculator(num1, num2, operator):
    """
    Performs a calculation based on the operator.
    
    Args:
        num1 (float): The first number.
        num2 (float): The second number.
        operator (str): The operator (+, -, *, /).
        
    Returns:
        float: The result of the calculation.
        str: An error message if the operation is invalid.
    """
    if operator == '+':
        return num1 + num2
    elif operator == '-':
        return num1 - num2
    elif operator == '*':
        return num1 * num2
    elif operator == '/':
        # Handle division by zero
        if num2 == 0:
            return "Error: Cannot divide by zero."
        return num1 / num2
    else:
        return "Error: Invalid operator. Please use +, -, *, or /."

# Main part of the program
try:
    # Get user input
    number1 = float(input("Enter the first number: "))
    number2 = float(input("Enter the second number: "))
    op = input("Enter an operator (+, -, *, /): ")
    
    # Call the calculator function
    result = calculator(number1, number2, op)
    
    # Print the result
    print(f"The result is: {result}")
    
except ValueError:
    print("Invalid input. Please enter valid numbers.")
