import tkinter as tk
from tkinter import ttk
import math


class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        
        self.current_number = ""
        self.previous_number = ""
        self.operation = ""
        self.result = ""
        
        self.create_widgets()
        
    def create_widgets(self):
        # Display frame
        display_frame = ttk.Frame(self.root, padding="10")
        display_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Display entry
        self.display = ttk.Entry(display_frame, font=("Arial", 24), justify="right")
        self.display.grid(row=0, column=0, columnspan=4, sticky=(tk.W, tk.E), pady=10)
        self.display.insert(0, "0")
        
        # Button frame
        button_frame = ttk.Frame(self.root, padding="10")
        button_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        for i in range(5):
            button_frame.rowconfigure(i, weight=1)
        for i in range(4):
            button_frame.columnconfigure(i, weight=1)
        
        # Define buttons
        buttons = [
            ('C', 0, 0, self.clear),
            ('±', 0, 1, self.toggle_sign),
            ('%', 0, 2, self.percentage),
            ('÷', 0, 3, lambda: self.set_operation('/')),
            
            ('7', 1, 0, lambda: self.append_number('7')),
            ('8', 1, 1, lambda: self.append_number('8')),
            ('9', 1, 2, lambda: self.append_number('9')),
            ('×', 1, 3, lambda: self.set_operation('*')),
            
            ('4', 2, 0, lambda: self.append_number('4')),
            ('5', 2, 1, lambda: self.append_number('5')),
            ('6', 2, 2, lambda: self.append_number('6')),
            ('-', 2, 3, lambda: self.set_operation('-')),
            
            ('1', 3, 0, lambda: self.append_number('1')),
            ('2', 3, 1, lambda: self.append_number('2')),
            ('3', 3, 2, lambda: self.append_number('3')),
            ('+', 3, 3, lambda: self.set_operation('+')),
            
            ('0', 4, 0, lambda: self.append_number('0')),
            ('.', 4, 2, self.append_decimal),
            ('=', 4, 3, self.calculate),
        ]
        
        # Create buttons
        for (text, row, col, command) in buttons:
            if text == '0':
                btn = ttk.Button(button_frame, text=text, command=command)
                btn.grid(row=row, column=col, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), padx=2, pady=2)
            else:
                btn = ttk.Button(button_frame, text=text, command=command)
                btn.grid(row=row, column=col, sticky=(tk.W, tk.E, tk.N, tk.S), padx=2, pady=2)
        
        # Configure root grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        self.root.rowconfigure(1, weight=3)
        
    def append_number(self, number):
        if self.display.get() == "0" or self.display.get() == self.result:
            self.display.delete(0, tk.END)
            self.display.insert(0, number)
        else:
            self.display.insert(tk.END, number)
    
    def append_decimal(self):
        if '.' not in self.display.get():
            self.display.insert(tk.END, '.')
    
    def clear(self):
        self.display.delete(0, tk.END)
        self.display.insert(0, "0")
        self.current_number = ""
        self.previous_number = ""
        self.operation = ""
        self.result = ""
    
    def toggle_sign(self):
        current = self.display.get()
        if current != "0":
            if current.startswith('-'):
                self.display.delete(0, tk.END)
                self.display.insert(0, current[1:])
            else:
                self.display.delete(0, tk.END)
                self.display.insert(0, '-' + current)
    
    def percentage(self):
        try:
            current = float(self.display.get())
            result = current / 100
            self.display.delete(0, tk.END)
            self.display.insert(0, str(result))
        except ValueError:
            pass
    
    def set_operation(self, op):
        self.previous_number = self.display.get()
        self.operation = op
        self.display.delete(0, tk.END)
        self.display.insert(0, "0")
    
    def calculate(self):
        if self.previous_number and self.operation:
            self.current_number = self.display.get()
            try:
                prev = float(self.previous_number)
                curr = float(self.current_number)
                
                if self.operation == '+':
                    result = prev + curr
                elif self.operation == '-':
                    result = prev - curr
                elif self.operation == '*':
                    result = prev * curr
                elif self.operation == '/':
                    if curr != 0:
                        result = prev / curr
                    else:
                        self.display.delete(0, tk.END)
                        self.display.insert(0, "Error")
                        return
                
                # Format result
                if result == int(result):
                    result = int(result)
                    
                self.result = str(result)
                self.display.delete(0, tk.END)
                self.display.insert(0, self.result)
                
                # Reset for next calculation
                self.previous_number = ""
                self.operation = ""
                
            except ValueError:
                self.display.delete(0, tk.END)
                self.display.insert(0, "Error")


def main():
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()


if __name__ == "__main__":
    main()