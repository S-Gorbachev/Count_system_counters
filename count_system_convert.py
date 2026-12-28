import tkinter as tk

def num(i):
    global res
    res += str(i)
    request.config(text=res)
    error.config(text="")

def recount():
    try:
        global res, base, answer, error
        if res == '0':
            answer.config(text="0")
            return
        if base >= 2:
            symbols = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
            n = int(res)
            ans = ''
            while n > 0:
                ans = symbols[n % base] + ans
                n //= base
            answer.config(text=str(ans))
        else:
            if int(res) <= 25:
                oneBase = "|" * int(res)
            else:
                oneBase = f"| * {res}"
            answer.config(text=oneBase)
    except ValueError:
        error.config(text="Ошибка: вы не ввели число!")

def increase():
    global base
    if base < 36:
        base += 1
    basic.config(text=str(base))

def decrease():
    global base
    if base > 1:
        base -= 1
    basic.config(text=str(base))

def clear():
    global res
    res = ''
    request.config(text='')
    answer.config(text='')

root = tk.Tk()

res = ''
base = 10
mode = 0

for i in range(1, 10):
    button = tk.Button(root, text=str(i), height=1, width=20, command=lambda i=i: num(i), font=("Trebuchet MS", 12))
    button.grid(row=((i - 1) // 3) + 1, column=((i - 1) % 3) + 1)
button = tk.Button(root, text='clear', height=1, width=20, command=clear, font=("Trebuchet MS", 12))
button.grid(row=4, column=1)
button = tk.Button(root, text='0', height=1, width=20, command=lambda i=0: num(i), font=("Trebuchet MS", 12))
button.grid(row=4, column=2)
result = tk.Button(root, text='result', height=1, width=20, command=recount, font=("Trebuchet MS", 12))
result.grid(row=4, column=3)
basic = tk.Label(root, text='10', font=("Trebuchet MS", 12))
basic.grid(row=5, column=2)
left = tk.Button(root, text='-', height=1, width=20, font=("Trebuchet MS", 12), command=decrease)
left.grid(row=5, column=1)
right = tk.Button(root, text='+', height=1, width=20, font=("Trebuchet MS", 12), command=increase)
right.grid(row=5, column=3)
request_text = tk.Label(root, text='Число', font=("Trebuchet MS", 12))
request_text.grid(row=6, column=1)
answer_text = tk.Label(root, text='Результат', font=("Trebuchet MS", 12))
answer_text.grid(row=6, column=3)
request = tk.Label(root, text='', font=("Trebuchet MS", 12))
request.grid(row=7, column=1)
answer = tk.Label(root, text='', font=("Trebuchet MS", 12))
answer.grid(row=7, column=3)
error = tk.Label(root, text='', font=("Trebuchet MS", 12))
error.grid(row=8, column=2)

root.mainloop()