from tkinter import *

root = Tk()
root.title("Calculator")
root.configure(bg="#1c1c1c")

# Window size
root.geometry("360x520")
root.minsize(300, 450)

expression = ""

# ---------------- Functions ---------------- #

def press(num):
    global expression
    expression += str(num)
    equation.set(expression)

def clear():
    global expression
    expression = ""
    equation.set("")

def delete():
    global expression
    expression = expression[:-1]
    equation.set(expression)

def percent():
    global expression
    try:
        result = str(eval(expression) / 100)
        equation.set(result)
        expression = result
    except:
        equation.set("Error")
        expression = ""

def equal():
    global expression
    try:
        result = str(eval(expression))
        equation.set(result)
        expression = result
    except:
        equation.set("Error")
        expression = ""

# ---------------- Display ---------------- #

equation = StringVar()

display = Entry(
    root, textvariable=equation,
    font=("Segoe UI", 24),
    bg="#000000", fg="#00ffcc",
    bd=0, justify="right"
)
display.pack(fill="both", ipady=25, pady=10, padx=10)

# ---------------- Buttons ---------------- #

frame = Frame(root, bg="#1c1c1c")
frame.pack(expand=True, fill="both")

buttons = [
    ("AC",1,0), ("%",1,1), ("del",1,2), ("/",1,3),
    ("1",2,0), ("2",2,1), ("3",2,2), ("*",2,3),
    ("4",3,0), ("5",3,1), ("6",3,2), ("-",3,3),
    ("7",4,0), ("8",4,1), ("9",4,2), ("+",4,3),
    ("0",5,0), ("00",5,1), (".",5,2), ("=",5,3)
]

for text, row, col in buttons:
    if text == "=":
        cmd = equal
        bg = "#34c759"
    elif text == "DEL":
        cmd = delete
        bg = "#555555"

    elif text == "%":
        cmd = percent
        bg = "#555555"

    elif text in "+-*/":
        cmd = lambda t=text: press(t)
        bg = "#ff9500"
    else:
        cmd = lambda t=text: press(t)
        bg = "#333333"

    Button(
        frame, text=text,
        command=cmd,
        font=("Segoe UI", 18),
        bg=bg, fg="white",
        bd=0,
        activebackground="#777777"
    ).grid(row=row, column=col, sticky="nsew", padx=5, pady=5)

# Clear button (full width)
Button(
    frame, text="AC",
    command=clear,
    font=("Segoe UI", 18),
    bg="#ff3b30", fg="white",
    bd=0
).grid(row=1, column=0, columnspan=1, sticky="nsew", padx=5, pady=5)


Button(
    frame, text="del",
    command=delete,
    font=("Segoe UI", 18),
    bg= "#555555", fg="white",
    bd=0
).grid(row=1, column=2, columnspan=1, sticky="nsew", padx=5, pady=5)





# ---------------- Responsive Layout ---------------- #

for i in range(7):
    frame.rowconfigure(i, weight=1)
for j in range(4):
    frame.columnconfigure(j, weight=1)

root.mainloop()
