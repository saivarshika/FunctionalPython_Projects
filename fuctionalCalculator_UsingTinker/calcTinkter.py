import tkinter as tk

window = tk.Tk()
window.title("Calculator")
window.geometry("300x400")

entry = tk.Entry(window, width=20, font=("Arial", 20), justify="right")
entry.grid(row=0, column=0, columnspan=4)


def click(value):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + str(value))


def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")


def clear():
    entry.delete(0, tk.END)


buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+'
]

row = 1
col = 0

for button in buttons:

    if button == '=':
        cmd = calculate
    else:
        cmd = lambda b=button: click(b)

    tk.Button(
        window,
        text=button,
        width=5,
        height=2,
        font=("Arial", 16),
        command=cmd
    ).grid(row=row, column=col)

    col += 1

    if col > 3:
        col = 0
        row += 1

tk.Button(
    window,
    text="C",
    width=22,
    height=2,
    font=("Arial", 16),
    command=clear
).grid(row=5, column=0, columnspan=4)

window.mainloop()
