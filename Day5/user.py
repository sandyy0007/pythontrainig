from tkinter import *

root = Tk()
root.title("Entry Widget & Keyboard Shortcuts")
root.geometry("400x300")

# Label
Label(root, text="Enter Your Name:", font=("Arial", 12)).pack(pady=10)

# Entry Widget
entry = Entry(root, font=("Arial", 12), width=25)
entry.pack(pady=10)

# Button Function
def submit():
    name = entry.get()
    result.config(text="Hello " + name)

# Clear Function
def clear():
    entry.delete(0, END)
    result.config(text="")

# Submit Button
Button(root, text="Submit", command=submit).pack(pady=5)

# Clear Button
Button(root, text="Clear", command=clear).pack(pady=5)

# Result Label
result = Label(root, text="", font=("Arial", 12))
result.pack(pady=10)

# Keyboard Shortcuts

# Enter = Submit
root.bind("<Return>", lambda event: submit())

# Ctrl+A = Select All
entry.bind("<Control-a>", lambda event: entry.select_range(0, END))

# Ctrl+C = Copy
entry.bind("<Control-c>", lambda event: entry.event_generate("<<Copy>>"))

# Ctrl+V = Paste
entry.bind("<Control-v>", lambda event: entry.event_generate("<<Paste>>"))

# Ctrl+X = Cut
entry.bind("<Control-x>", lambda event: entry.event_generate("<<Cut>>"))

# Escape = Clear
root.bind("<Escape>", lambda event: clear())

# Focus Entry
entry.focus()

root.mainloop()
