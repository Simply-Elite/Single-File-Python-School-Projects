import tkinter as tk
import math

# ---------------- Functions ---------------- #

def press(value):
    display.insert(tk.END, value)

def clear():
    display.delete(0, tk.END)

def equal():
    try:
        expr = display.get()

        expr = expr.replace("^", "**")
        expr = expr.replace("√(", "math.sqrt(")

        result = eval(expr)
        display.delete(0, tk.END)
        display.insert(0, result)

    except:
        if display.get() == "" or display.get() == "No Expression":
            display.delete(0, tk.END)
            display.insert(0, "No Expression")
        else:
            display.delete(0, tk.END)
            display.insert(0, "Error")

# ---------------- Window ---------------- #

root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("420x620")
root.configure(bg="#222222")
root.resizable(False, False)

# ---------------- Display ---------------- #

display = tk.Entry(
    root,
    font=("Segoe UI", 24),
    bd=0,
    bg="#333333",
    fg="white",
    justify="right"
)

display.pack(fill="x", padx=15, pady=15, ipady=20)

# ---------------- Button Frame ---------------- #

frame = tk.Frame(root, bg="#222222")
frame.pack(expand=True, fill="both", padx=10, pady=10)

buttons = [
    ["C", "^", "%", "*"],
    ["√(","(", ")", "/"],
    ["7", "8", "9", "-"],
    ["4", "5", "6", "+"],
    ["1", "2", "3", "="],
    ["0","",".", ""]
]

# ---------------- Create Buttons ---------------- #

for r, row in enumerate(buttons):
    for c, text in enumerate(row):

        if text == "":
            continue

        bg = "#444444"
        fg = "white"

        if text in ["+", "-", "*", "/", "^", "%"]:
            bg = "#ff9500"

        elif text == "=":
            bg = "#4CAF50"

        elif text == "C":
            bg = "#e53935"

        btn = tk.Button(
            frame,
            text=text,
            font=("Segoe UI", 18, "bold"),
            bg=bg,
            fg=fg,
            bd=0,
            activebackground="#666666",
            cursor="hand2"
        )

        if text == "0":
            btn.grid(
                row=r,
                column=c,
                columnspan=2,  # 0 takes 2 columns
                padx=5,
                pady=5,
                sticky="nsew",
                ipadx=10,
                ipady=10
            )

        elif text == "=":
            btn.grid(
                row=r,
                column=c,
                rowspan=2,  # = takes 2 rows
                padx=5,
                pady=5,
                sticky="nsew",
                ipadx=10,
                ipady=10
            )

        else:
            btn.grid(
                row=r,
                column=c,
                padx=5,
                pady=5,
                sticky="nsew",
                ipadx=10,
                ipady=10
            )

        if text == "=":
            btn.config(command=equal)
        elif text == "C":
            btn.config(command=clear)
        else:
            btn.config(command=lambda t=text: press(t))

# Make cells expand evenly
for i in range(6):
    frame.grid_rowconfigure(i, weight=1)

for i in range(4):
    frame.grid_columnconfigure(i, weight=1)

root.mainloop()