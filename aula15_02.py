import tkinter as tk

root = tk.Tk()
root.title("Cadastro de alunos")
root.geometry("500x500")

root.configure(background="#fefae0")
label_style =  {"background":"#fefae0", "fg":"#000000", "font":("Arial", 12, "bold")} #bold = negrito
entry_style = {"bg":"#004e89", "fg":"#ffffff"}


tk.Label(root, text="nome", **label_style).grid(row=0, column=0, padx=10, pady=10)
entry_nome = tk.Entry(root, **entry_style)
entry_nome.grid(row=0, column=1, padx=10, pady=10)
tk.Label(root, text="nota 1", **label_style).grid(row=1, column=0,padx=10, pady=10)
entry_nota1 = tk.Entry(root, **entry_style)
entry_nota1.grid(row=1, column=1, padx=10, pady=10)
tk.Label(root, text="nota 2", **label_style).grid(row=2, column=0,padx=10, pady=10)
entry_nota2 = tk.Entry(root, **entry_style)
entry_nota2.grid(row=2, column=1, padx=10, pady=10)





root.mainloop()