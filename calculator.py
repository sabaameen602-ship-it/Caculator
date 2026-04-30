import tkinter as tk
import math

def calculate():
    try:
        # This handles the basic calculation
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def square():
    try:
        val = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(val**2))
    except:
        entry.delete(0, tk.END)

def sqrt():
    try:
        val = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(math.sqrt(val)))
    except:
        entry.delete(0, tk.END)

root = tk.Tk()
root.title("Lab 10 Calculator")

entry = tk.Entry(root)
entry.pack()

tk.Button(root, text="Calculate", command=calculate).pack()
tk.Button(root, text="Square (x²)", command=square).pack()
tk.Button(root, text="Square Root (√)", command=sqrt).pack()

root.mainloop()