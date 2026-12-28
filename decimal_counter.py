import tkinter as tk
import math
import time

res = ""
req = ""
base = 10

def enter(c):
    global req, req_label
    req += str(c)
    req_label.config(text=req)

def calculate():
    global base, res

    res = ""
    symbols = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    b = int(base)
    answer = 0
    l = len(req)

    if not req:
        res_label.config(text="", font=("Trebuchet MS", 20))
        return
    for d in range(l):
        mean = symbols.find(req[d])
        if mean >= b:
            res_label.config(text="")
            return
        answer += mean * b ** (l - d - 1)
    res = str(answer)
    res_label.config(text=res, font=("Trebuchet MS", 20))

def increase():
    global base, symbols
    if base < 36:
        base += 1
    else:
        return
    base_label.config(text=f"base: {base}", font=("Trebuchet MS", 20))
    number = tk.Button(root, text=symbols[base-1], command=lambda c=base-1: enter(symbols[c]), height=1, width=10,
                       font=('Trebuchet MS', 20))
    row = math.floor((base - 1) / 6)
    column = (base - 1) % 6
    number.grid(row=row, column=column)

def decrease():
    global base
    if base > 2:
        base -= 1
    else:
        return
    base_label.config(text=f"base: {base}", font=("Trebuchet MS", 20))
    number = tk.Button(root, text='', height=1, width=10,
                       font=('Trebuchet MS', 20), bg="gray", fg="gray")
    row = math.floor(base / 6)
    column = base % 6
    number.grid(row=row, column=column)

def backspace():
    global req
    req = req[:-1]
    req_label.config(text=req, font=("Trebuchet MS", 20))

def clear():
    global req, res, req_label, res_label
    req = ""
    res = ""
    req_label.config(text=req)
    res_label.config(text=res)

root = tk.Tk()
root.title('Decimal Counter')

symbols = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

for i in range(0, base):
    number = tk.Button(root, text=symbols[i], command=lambda c=i: enter(symbols[c]), height=1, width=10, font=('Trebuchet MS', 20))
    row = math.floor(i / 6)
    column = i % 6
    number.grid(row=row, column=column)

for i in range(base, 36):
    number = tk.Button(root, text="", height=1, width=10,
                           font=('Trebuchet MS', 20), bg="gray", fg="gray")
    row = math.floor(i / 6)
    column = i % 6
    number.grid(row=row, column=column)

base_label = tk.Label(root, text=f"base: {base}", font=("Trebuchet MS", 15))
base_label.config(width=10, font=('Trebuchet MS', 20))
base_label.grid(row=6, column=0)
res_label = tk.Label(root, text=res)
res_label.config(font=('Trebuchet MS', 20))
res_label.grid(row=7, column=5)
request_label = tk.Label(root, text="Число:", font=("Trebuchet MS", 20))
request_label.grid(row=7, column=0)
req_label = tk.Label(root, text=req)
req_label.config(height=1, width=10, font=('Trebuchet MS', 20))
req_label.grid(row=7, column=1)
increment = tk.Button(root, text='+', command=increase)
increment.config(height=1, width=10, font=('Trebuchet MS', 20))
increment.grid(row=6, column=4)
decrement = tk.Button(root, text='-', command=decrease)
decrement.config(height=1, width=10, font=('Trebuchet MS', 20))
decrement.grid(row=6, column=1)
calculate_button = tk.Button(root, text='=', command=calculate)
calculate_button.config(height=1, width=10, font=('Trebuchet MS', 20))
calculate_button.grid(row=6, column=2)
backspace_button = tk.Button(root, text='Backspace', command=backspace)
backspace_button.config(height=1, width=10, font=('Trebuchet MS', 20))
backspace_button.grid(row=6, column=3)
clear_button = tk.Button(root, text='clear', command=clear)
clear_button.config(height=1, width=10, font=('Trebuchet MS', 20))
clear_button.grid(row=6, column=5)

answer_label = tk.Label(root, text="Результат:")
answer_label.config(font=('Trebuchet MS', 20))
answer_label.grid(row=7, column=4)

root.mainloop()