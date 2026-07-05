import tkinter as tk
from database import get_connection
from psycopg2.extras import DictCursor
from tkinter import ttk
from youtube_request import parsing_book
from ai_agent import searching_ai


connection = get_connection()
cursor = connection.cursor(cursor_factory = DictCursor)



window = tk.Tk()
window.title("book parser")
window.geometry("400x300")    



def new_window():

    for elements in window.winfo_children():
        elements.destroy()

    window.title("Choose genres")
    window.geometry("400x300")

    

    genre_var = tk.StringVar(window)
    genre_var.set("fantasy")

    tk.Radiobutton(window, text="Fantasy", variable=genre_var, value="fantasy").pack()
    tk.Radiobutton(window, text="LitRPG", variable=genre_var, value="litrpg").pack()
    tk.Radiobutton(window, text="Popadansy", variable=genre_var, value="popadansy").pack()


    label1 =tk.Label(window, text="От:")
    label1.pack()


    entry_from = tk.Entry(window, width=10)
    entry_from.pack()


    label2 = tk.Label(window, text="До:")
    label2.pack()


    entry_to = tk.Entry(window, width=10)
    entry_to.pack()
     
    label3 = tk.Label(window, text = "Ai request: ")
    label3.pack()

    entry_ai = tk.Entry(window, width = 10)
    entry_ai.pack()

    def start_parsing():
        genre = genre_var.get()
        start = entry_from.get()
        finish = entry_to.get()
        ai = str(entry_ai.get())

        if not start or not finish:
            print("Enter the numbers")
            return

        try:

            start_num = int(start)
            finish_num = int(finish)

            if start_num >= finish_num:
                print('Error')
                return
            
            parsing_book(genre, start_num, finish_num)
            searching_ai(ai)
        
        except ValueError:
            print("Error123")
        

        tree = ttk.Treeview(window, columns = ('id', 'title'), show = 'headings')

        tree.heading("id", text = 'id')
        tree.heading("title", text = 'title')

        tree.column("id", width = 50)
        tree.column("title", width = 200)



        scroll = ttk.Scrollbar(window, orient = 'vertical', command = tree.yview)
        tree.configure(yscrollcommand=scroll.set)

        tree.pack(side='left', fill='both', expand=True, padx=10, pady=10)
        scroll.pack(side='right', fill='y', pady=10)

        cursor.execute("SELECT id,title FROM ai")
        rows = cursor.fetchall()
        for row in rows:
            tree.insert('', 'end', values = row)

    
    butt = tk.Button(window, text = "start parsing", command = start_parsing)
    butt.pack(pady=10)

        



label = tk.Label(window, text = "book parser")
button = tk.Button(window, text = "Searching books", command = new_window)

label.pack()
button.pack()



window.mainloop()