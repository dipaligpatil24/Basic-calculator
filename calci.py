"""This is Simple Calcultor Project  """
import math
def add(n1, n2): 
    return n1 + n2

def sub(n1, n2): 
    return n1 - n2

def mul(n1, n2): 
    return n1 * n2

def div(n1, n2): 
    if n2 == 0:
        return "Cannot divide by zero"
    return n1 / n2

while True:
    print("\nPlease enter your choice:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Square")
    print("6. Cube")
    print("7. Square root")
    print("8. Cube root")
    print("9. Exit")
    
    ch = int(input("Select operation: "))

    if ch == 9:
        print("Exiting program. Goodbye!")
        break

    if ch in [1, 2, 3, 4]:
        n1 = float(input("Enter first number: "))
        n2 = float(input("Enter second number: "))

        if ch == 1:
            print("Addition =", add(n1, n2))
        elif ch == 2:
            print("Subtraction =", sub(n1, n2))
        elif ch == 3:
            print("Multiplication =", mul(n1, n2))
        elif ch == 4:
            print("Division =", div(n1, n2))
            
    elif ch in [5, 6, 7, 8]:
        n= float(input("Enter the number: "))
        
        if ch == 5:
            print("Square =", pow(n, 2))
        elif ch == 6:
            print("Cube =", pow(n, 3))
        elif ch == 7:
            print("Square root=", math.sqrt(n))
        elif ch == 8:
            print("Cube root =", (n)**(1/3))
    else :
        print("Invalid choice. Please select between 1 to 9.")

  
  
  
