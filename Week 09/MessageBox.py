import tkinter as tk
from tkinter import messagebox


def message(title, text):
    messagebox.showinfo(title, text)


root = tk.Tk()
root.title("Message Box")
root.geometry("300x200")


tk.Button(root, text="Message", command=lambda: message("Test", "Test Message")).pack(pady=50)


root.mainloop()







