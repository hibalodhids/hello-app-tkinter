import tkinter as tk
from tkinter import messagebox


def greet_user():
    name = entry.get()
    if name.strip() == "":
        messagebox.showwarning("Input Error", "Please enter your name.")
    else:
        messagebox.showinfo("Greeting", f"Hello, {name}!")


root = tk.Tk()
root.title("Hello App")
root.geometry("1000x550")

label = tk.Label(root, text="Enter your name:")
label.pack(pady=20, padx=30)

entry = tk.Entry(root, width=30)
entry.pack(pady=20, padx=30)

button = tk.Button(root, text="Greet Me", command=greet_user)
button.pack(pady=20, padx=30)

root.mainloop()