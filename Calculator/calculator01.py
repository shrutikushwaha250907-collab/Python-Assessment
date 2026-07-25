def add(num1, num2):
    return num1 + num2

def subtract(num1, num2):
    return num1 - num2

def multiply(num1, num2):
    return num1 * num2

def divide(num1, num2):
    if num2 == 0:
        return "Error! Division by zero."
    return num1 / num2

def calculator():
    print("Enter 1 to add")
    print("Enter 2 to sub")
    print("Enter 3 to multiply")
    print("Enter 4 to divide")
    
    operation = input("Operation to perform (1/2/3/4): ")
    
    if operation in ["1", "2", "3", "4"]:
        num1 = int(input("Enter a number : "))
        num2 = int(input("Enter another number : "))
        
        if operation == "1":
            result = add(num1, num2)
            print(f"Addition of two numbers: {result}")
        elif operation == "2":
            result = subtract(num1, num2)
            print(f"Subtraction of two numbers: {result}")
        elif operation == "3":
            result = multiply(num1, num2)
            print(f"Multiplication of two numbers: {result}")
        elif operation == "4":
            result = divide(num1, num2)
            print(f"Division of two numbers: {result}")
    else:
        print("Choose only 1, 2, 3, or 4")

calculator()