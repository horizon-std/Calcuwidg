import tkinter as tk
from tkinter import messagebox
import math
import re

class Calcuwidg:
    LIBRARY = {
        "basic": ["+", "-", "*", "/"],
        "advanced": ["+", "-", "*", "/", "//", "^", "√", "Δ", ","]
    }

    def __init__(self, tk_window, operators="basic", btn_color="white", entry_align="right"):
        self.root = tk_window
        self.btn_color = btn_color
        self.equation = ""
        
        if isinstance(operators, str) and operators.lower() in self.LIBRARY:
            self.op_list = self.LIBRARY[operators.lower()]
        else:
            self.op_list = operators

        self.display = tk.Entry(
            tk_window, font=("Arial", 20), borderwidth=2, justify=entry_align
        )
        self.display.grid(row=0, column=0, columnspan=4, sticky="nsew", pady=10)
        self._build_keypad()

    def _build_keypad(self):
        btns = ['7', '8', '9', '4', '5', '6', '1', '2', '3', '0', '.', 'C']
        all_btns = btns + self.op_list + ["="]
        
        row, col = 1, 0
        for b in all_btns:
            cmd = lambda x=b: self._handle_press(x)
            tk.Button(
                self.root, text=b, width=5, height=2,
                bg=self.btn_color, command=cmd
            ).grid(row=row, column=col, sticky="nsew", padx=1, pady=1)
            col += 1
            if col > 3:
                col = 0; row += 1

    def _handle_press(self, char):
        if char == "=": self._calculate()
        elif char == "C": self.equation = ""
        else: self.equation += str(char)
        self._update()

    def _calculate(self):
        try:
            p = self.equation
            
            # 1. Handle Δ n1,n2 -> math.hypot(n1, n2)
            # This finds Δ followed by two numbers and converts it to the hypotenuse formula
            delta_pattern = r"Δ(\d+\.?\d*),(\d+\.?\d*)"
            p = re.sub(delta_pattern, r"math.hypot(\1,\2)", p)

            # 2. Handle √X -> math.sqrt(X)
            p = re.sub(r"√(\d+\.?\d*)", r"math.sqrt(\1)", p)

            # 3. Handle Powers
            p = p.replace("^", "**")
            
            # 4. Evaluate with math context
            res = eval(p, {"math": math, "__builtins__": None}, {})
            self.equation = str(round(res, 4))
        except Exception:
            messagebox.showerror("Math Error", "Check your Δ syntax (e.g., Δ3,4)")
            self.equation = ""
        self._update()

    def _update(self):
        self.display.delete(0, tk.END)
        self.display.insert(0, self.equation)tion)