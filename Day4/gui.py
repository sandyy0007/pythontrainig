
import tkinter as tk
from tkinter import messagebox
from tkinter import PhotoImage

root = tk.Tk()
root.title("My Tinker app")

icon = PhotoImage(file="./crown.ico")
root.iconphoto(False, icon)
root.geometry("400x300")
root.mainloop()
