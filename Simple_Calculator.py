# 1. Making the operation functions
# Addition function, it returns number1 + number2
def addition(num1, num2):
    return num1 + num2

# Subtraction function, it returns number1 - number2
def subtraction(num1, num2):
    return num1 - num2

# Product function, it returns number1 * number2
def product(num1, num2):
    return num1 * num2

# division function, it returns number1 / number2
def division(num1, num2):
    return num1 / num2

# =================================================

# 2. Starting to make the menu
print("==========================================")
print("Simple Calculator: by Asser Mohammed")
print("==========================================")
while True: # Theory: Making a repeated calculations and user can choose whether continue or exit
    choice = 0
    print("1. Start calculator.")
    print("2. Exit calculator")
    choice = int(input("Choose the number: ")) # This is user choice if he wrote any number than 1 or 2 the program will ask the same question again
    
    if choice == 1:
        # the selection for number1, number2 and the operator
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
        operator = input("Enter the operator (+ || - || * || /): ")
        
        if operator == '+':
            print(f"The Addition of {num1} and {num2} = {addition(num1, num2)}")
            
        elif operator == '-':
            print(f"The subtraction of {num1} and {num2} = {subtraction(num1, num2)}")
            
        elif operator == '*':
            print(f"The product of {num1} and {num2} = {product(num1, num2)}")
        
        elif operator == '/':
            if num2 == 0:
                print("Error, Invalid calculate you cannot divide on 0")
            else:
                print(f"The division of {num1} and {num2} = {division(num1, num2)}")
        else:
            print("Invalid operator, please try again.")
    elif choice == 2:
        # to terminate the calculator
        break