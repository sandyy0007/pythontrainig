import tkinter as tk

root = tk.Tk()
root.geometry("400x300")

btn1 = tk.Button(root, text="Welcome")
btn2 = tk.Button(root, text="login")
btn3 = tk.Button(root, text="register")
btn1.pack()
btn2.pack()

btn1.pack()
btn2.pack()
btn3.pack()

root.mainloop()

import tkinter as tk

root = tk.Tk()
root.geometry("400x300")

tk.Label(root, text="Username").grid(row=0, column=0)
tk.Entry(root).grid(row=0, column=1)

tk.Label(root, text="Password").grid(row=1, column=0)
tk.Entry(root).grid(row=1, column=1)

tk.Button(root, text="Login").grid(row=2, column=1)

root.mainloop()

import tkinter as tk

root = tk.Tk()
root.geometry("400x300")

btn1 = tk.Button(root, text="Click Me")
btn1.place(x=100, y=100)

btn2 = tk.Button(root, text="Submit")
btn2.place(x=200, y=150)

root.mainloop()
