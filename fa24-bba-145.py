Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> # Program to check if a number is positive, negative, or zero
... 
... try:
...     number = float(input("Enter a number: "))
... 
...     if number > 0:
...         print("The number is positive.")
...     elif number < 0:
...         print("The number is negative.")
...     else:
...         print("The number is zero.")
... except ValueError:
...     print("Invalid input. Please enter a valid number.")
... # Leap Year Checker
... 
... try:
...     year = int(input("Enter a year: "))
... 
...     if (year % 4 == 0):
...         if (year % 100 == 0):
...             if (year % 400 == 0):
...                 print(f"{year} is a leap year.")
...             else:
...                 print(f"{year} is not a leap year.")
...         else:
...             print(f"{year} is a leap year.")
...     else:
...         print(f"{year} is not a leap year.")
... 
... except ValueError:
...     print("Invalid input. Please enter a valid year (numeric value).")
... # Simple Calculator Program
... 
... try:
... # Get input from the user
...     num1 = float(input("Enter the first number: "))
...     operator = input("Enter an operator (+, -, *, /): ")
...     num2 = float(input("Enter the second number: "))
... 
... # Perform calculation based on operator
    if operator == "+":
        print("Result:", num1 + num2)
    elif operator == "-":
        print("Result:", num1 - num2)
    elif operator == "*":
        print("Result:", num1 * num2)
    elif operator == "/":
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Error: Cannot divide by zero.")
    else:
        print("Invalid operator. Please use +, -, *, or /.")
        
except ValueError:
    print("Invalid input. Please enter numeric values.")
# Grade Calculator Program

try:
    marks = float(input("Enter the student's marks (0 to 100): "))

    if marks < 0 or marks > 100:
        print("Invalid marks. Please enter a value between 0 and 100.")
    elif marks >= 85:
        print("Grade: A")
    elif marks >= 70:
        print("Grade: B")
    elif marks >= 50:
        print("Grade: C")
    else:
        print("Grade: F")

except ValueError:
    print("Invalid input. Please enter numeric marks.")
