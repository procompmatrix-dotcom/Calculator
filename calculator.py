import tkinter as tk
from tkinter import messagebox
import math

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Калькулятор")
        self.root.geometry("300x400")
        self.root.resizable(False, False)
        
        # Переменные для хранения данных
        self.current_input = ""
        self.operation = None
        self.first_number = None
        self.new_input = True
        
        # Создание элементов интерфейса
        self.create_widgets()
        
    def create_widgets(self):
        # Поле для ввода и отображения результата
        self.display = tk.Entry(self.root, font=("Arial", 16), justify="right", 
                               bd=10, relief=tk.GROOVE)
        self.display.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=5, pady=5)
        self.display.insert(0, "0")
        
        # Кнопки
        buttons = [
            ['C', '⌫', '%', '/'],
            ['7', '8', '9', '*'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['+/-', '0', '.', '=']
        ]
        
        # Создание и размещение кнопок
        for i, row in enumerate(buttons):
            for j, text in enumerate(row):
                if text == '=':
                    btn = tk.Button(self.root, text=text, font=("Arial", 14),
                                  bg="lightblue", command=lambda x=text: self.on_button_click(x))
                elif text in ['C', '⌫']:
                    btn = tk.Button(self.root, text=text, font=("Arial", 14),
                                  bg="lightcoral", command=lambda x=text: self.on_button_click(x))
                else:
                    btn = tk.Button(self.root, text=text, font=("Arial", 14),
                                  command=lambda x=text: self.on_button_click(x))
                
                btn.grid(row=i+1, column=j, sticky="nsew", padx=2, pady=2)
        
        # Настройка растягивания ячеек
        for i in range(5):
            self.root.grid_rowconfigure(i+1, weight=1)
        for j in range(4):
            self.root.grid_columnconfigure(j, weight=1)
    
    def on_button_click(self, value):
        if value.isdigit() or value == '.':
            self.handle_number(value)
        elif value in ['+', '-', '*', '/', '%']:
            self.handle_operation(value)
        elif value == '=':
            self.calculate()
        elif value == 'C':
            self.clear()
        elif value == '⌫':
            self.backspace()
        elif value == '+/-':
            self.toggle_sign()
    
    def handle_number(self, value):
        if self.new_input:
            self.display.delete(0, tk.END)
            self.new_input = False
            
        current = self.display.get()
        
        if value == '.':
            if '.' not in current:
                if current == "":
                    self.display.insert(0, "0.")
                else:
                    self.display.insert(tk.END, ".")
        else:
            if current == "0" or current == "":
                self.display.delete(0, tk.END)
                self.display.insert(0, value)
            else:
                self.display.insert(tk.END, value)
    
    def handle_operation(self, op):
        if self.first_number is None:
            self.first_number = float(self.display.get())
            self.operation = op
            self.new_input = True
        else:
            self.calculate()
            self.first_number = float(self.display.get())
            self.operation = op
            self.new_input = True
    
    def calculate(self):
        if self.first_number is not None and self.operation and not self.new_input:
            try:
                second_number = float(self.display.get())
                
                if self.operation == '+':
                    result = self.first_number + second_number
                elif self.operation == '-':
                    result = self.first_number - second_number
                elif self.operation == '*':
                    result = self.first_number * second_number
                elif self.operation == '/':
                    if second_number == 0:
                        messagebox.showerror("Ошибка", "Деление на ноль невозможно!")
                        self.clear()
                        return
                    result = self.first_number / second_number
                elif self.operation == '%':
                    result = self.first_number % second_number
                
                # Округление до 10 знаков для избежания проблем с плавающей точкой ?
                if result.is_integer():
                    result = int(result)
                else:
                    result = round(result, 10)
                
                self.display.delete(0, tk.END)
                self.display.insert(0, str(result))
                self.first_number = None
                self.operation = None
                self.new_input = True
                
            except ValueError:
                messagebox.showerror("Ошибка", "Некорректный ввод!")
                self.clear()
    
    def clear(self):
        self.display.delete(0, tk.END)
        self.display.insert(0, "0")
        self.current_input = ""
        self.first_number = None
        self.operation = None
        self.new_input = True
    
    def backspace(self):
        current = self.display.get()
        if len(current) > 1:
            self.display.delete(len(current)-1, tk.END)
        else:
            self.display.delete(0, tk.END)
            self.display.insert(0, "0")
            self.new_input = True
    
    def toggle_sign(self):
        current = self.display.get()
        if current and current != "0":
            if current.startswith('-'):
                self.display.delete(0, tk.END)
                self.display.insert(0, current[1:])
            else:
                self.display.delete(0, tk.END)
                self.display.insert(0, '-' + current)

if __name__ == "__main__":
    root = tk.Tk()
    calculator = Calculator(root)
    root.mainloop()