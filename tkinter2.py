import tkinter as tk
from tkinter import ttk

root = tk.Tk()

combo = ttk.Combobox(root, values=["fantasy", "litrpg", "popadansy"])
combo.set("fantasy")
combo.pack()

root.mainloop()