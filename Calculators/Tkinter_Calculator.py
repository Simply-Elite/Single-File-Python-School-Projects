import math
import tkinter as tk
from tkinter import messagebox, ttk


OPERATIONS = {
    "Addition (+)": "+",
    "Subtraction (-)": "-",
    "Multiplication (*)": "*",
    "Division (/)": "/",
    "Power (**)": "**",
}


def operate(operator: str, numbers: list[float]) -> float:
    if operator == "+":
        return math.fsum(numbers)
    if operator == "-":
        result = numbers[0]
        for number in numbers[1:]:
            result -= number
        return result
    if operator == "*":
        return math.prod(numbers)
    if operator == "/":
        if len(numbers) != 2:
            raise ValueError("Division requires exactly two numbers.")
        return numbers[0] / numbers[1]
    if operator == "**":
        if len(numbers) != 2:
            raise ValueError("Power requires exactly two numbers.")
        return math.pow(numbers[0], numbers[1])
    raise ValueError("Choose a supported operation.")


def calculate() -> None:
    values = numbers_entry.get().strip()
    if not values:
        result_var.set("Enter numbers separated by commas.")
        return

    try:
        numbers = [float(value.strip()) for value in values.split(",")]
        if any(not math.isfinite(number) for number in numbers):
            raise ValueError("Enter finite numbers only.")
        result = operate(OPERATIONS[operation_var.get()], numbers)
    except (ValueError, ZeroDivisionError, OverflowError) as error:
        result_var.set(str(error))
        return

    result_var.set(f"Result: {result:g}")


def clear() -> None:
    numbers_entry.delete(0, tk.END)
    result_var.set("")
    numbers_entry.focus_set()


def main() -> None:
    global numbers_entry, operation_var, result_var

    root = tk.Tk()
    root.title("Simply Calculator")
    root.resizable(False, False)
    root.configure(padx=24, pady=22, background="#f4f6fb")

    style = ttk.Style(root)
    style.configure("Title.TLabel", font=("Segoe UI", 20, "bold"), background="#f4f6fb")
    style.configure("Hint.TLabel", font=("Segoe UI", 10), background="#f4f6fb", foreground="#5c6474")
    style.configure("Result.TLabel", font=("Segoe UI", 12, "bold"), background="#f4f6fb", foreground="#2457c5")
    style.configure("TButton", font=("Segoe UI", 10), padding=(12, 7))
    style.configure("TEntry", padding=8)
    style.configure("TCombobox", padding=6)

    ttk.Label(root, text="Simply Calculator", style="Title.TLabel").grid(
        row=0, column=0, columnspan=2, sticky="w"
    )
    ttk.Label(
        root,
        text="Enter numbers separated by commas, then choose an operation.",
        style="Hint.TLabel",
        wraplength=350,
    ).grid(row=1, column=0, columnspan=2, sticky="w", pady=(5, 20))

    ttk.Label(root, text="Numbers").grid(row=2, column=0, columnspan=2, sticky="w")
    numbers_entry = ttk.Entry(root, width=38)
    numbers_entry.grid(row=3, column=0, columnspan=2, sticky="ew", pady=(5, 14))
    numbers_entry.insert(0, "12, 3")

    ttk.Label(root, text="Operation").grid(row=4, column=0, columnspan=2, sticky="w")
    operation_var = tk.StringVar(value="Addition (+)")
    operation_menu = ttk.Combobox(
        root,
        textvariable=operation_var,
        values=list(OPERATIONS),
        state="readonly",
        width=34,
    )
    operation_menu.grid(row=5, column=0, columnspan=2, sticky="ew", pady=(5, 18))

    ttk.Button(root, text="Calculate", command=calculate).grid(row=6, column=0, sticky="ew", padx=(0, 6))
    ttk.Button(root, text="Clear", command=clear).grid(row=6, column=1, sticky="ew", padx=(6, 0))

    result_var = tk.StringVar()
    ttk.Label(root, textvariable=result_var, style="Result.TLabel", wraplength=350).grid(
        row=7, column=0, columnspan=2, sticky="w", pady=(18, 0)
    )

    root.bind("<Return>", lambda _event: calculate())
    numbers_entry.focus_set()
    root.mainloop()


if __name__ == "__main__":
    main()
