#!/usr/bin/env python3

class Calculator:
    def __init__(self):
        self.operations = {
            '+': self.add,
            '-': self.subtract,
            '*': self.multiply,
            '/': self.divide,
            '^': self.power,
            'sqrt': self.sqrt,
            '%': self.modulo
        }
    
    def add(self, a, b):
        return a + b
    
    def subtract(self, a, b):
        return a - b
    
    def multiply(self, a, b):
        return a * b
    
    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    
    def power(self, a, b):
        return a ** b
    
    def sqrt(self, a, b=None):
        if a < 0:
            raise ValueError("Cannot calculate square root of negative number")
        return a ** 0.5
    
    def modulo(self, a, b):
        if b == 0:
            raise ValueError("Cannot modulo by zero")
        return a % b
    
    def calculate(self, expression):
        parts = expression.split()
        
        if len(parts) == 2 and parts[0] == 'sqrt':
            try:
                num = float(parts[1])
                return self.sqrt(num)
            except ValueError as e:
                return f"Error: {e}"
        
        if len(parts) != 3:
            return "Error: Invalid expression. Use format: 'number operator number' or 'sqrt number'"
        
        try:
            num1 = float(parts[0])
            operator = parts[1]
            num2 = float(parts[2])
            
            if operator in self.operations:
                result = self.operations[operator](num1, num2)
                return result
            else:
                return f"Error: Unknown operator '{operator}'"
                
        except ValueError:
            return "Error: Invalid numbers in expression"
        except Exception as e:
            return f"Error: {e}"


def main():
    calc = Calculator()
    
    print("=== Command Line Calculator ===")
    print("Available operations: +, -, *, /, ^ (power), % (modulo), sqrt")
    print("Format: 'number operator number' or 'sqrt number'")
    print("Examples: '5 + 3', '10 / 2', 'sqrt 16'")
    print("Type 'quit' to exit\n")
    
    while True:
        expression = input("Enter calculation: ").strip()
        
        if expression.lower() == 'quit':
            print("Goodbye!")
            break
        
        if not expression:
            continue
        
        result = calc.calculate(expression)
        print(f"Result: {result}\n")


if __name__ == "__main__":
    main()