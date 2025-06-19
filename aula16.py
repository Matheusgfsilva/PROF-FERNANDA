import tkinter as tk
from PIL import Image, ImageTk
import mysql.connector
from tkinter import messagebox

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="aula17"
)
cursor = conn.cursor()

def limparcampos():
    entry_nome.delete(0, tk.END)
    entry_nota1.delete(0, tk.END)
    entry_nota2.delete(0, tk.END)

def cadastraraluno():
    nome = entry_nome.get()
    nota1 = float(entry_nota1.get())
    nota2 = float(entry_nota2.get())
    insert_query = '''insert into aluno(nome, nota1, nota2) values(%s, %s, %s)'''
    insert_values = (nome, nota1, nota2)
    cursor.execute(insert_query, insert_values)
    conn.commit()
    messagebox.showinfo('Cadastrado com sucesso')
    limparcampos()

def listaralunos():
    listbox.delete(0, tk.END)  # limpar a Listbox
    select_query = "select * from aluno"
    cursor.execute(select_query)
    alunos = cursor.fetchall()
    for nome, nota1, nota2 in alunos:
        listbox.insert(tk.END, f"{nome}, {nota1}, {nota2}")

def deltodos():
    cursor.execute("delete from aluno")
    conn.commit()
    messagebox.showinfo("Delteado com sucesso!")
    listaralunos()

def attnome():
    nome_antigo = entry_nome.get()
    nome_novo = entry_novonome.get()
    cursor.execute("select * from aluno where nome = %s", (nome_antigo,))
    aluno = cursor.fetchone()
    if aluno:
        cursor.execute("update aluno set nome = %s where nome = %s",(nome_novo, nome_antigo))
        conn.commit()

root = tk.Tk()
root.title("Interface gráfica")
root.geometry("500x500")
root.configure(bg="#c1121f")

label_style = {"bg":"#c1121f","fg":"#52b788", "font":("Arial", 12, "bold")}
entry_style = {"bg":"#03045e","fg":"#52b788"}

caminho = r"/Users/matheusgomes/Documents/Documentos py/PROF FERNANDA/logo-academico-novo-completo (1).gif"
img_original = Image.open(caminho)

img_redimensionada = img_original.resize((400, 200))  # Largura da janela
imagem = ImageTk.PhotoImage(img_redimensionada)

label_imagem = tk.Label(root, image=imagem, bg="#e0f7fa")
label_imagem.grid(row=0, column=0, columnspan=3, padx=10, pady=50)


tk.Label(root, text="nome", **label_style).grid(row=1, column=0, sticky="w",padx=10, pady=10)
entry_nome = tk.Entry(root, **entry_style)
entry_nome.grid(row=1, column=1, sticky="w", padx=10, pady=10)

tk.Label(root, text="nota 1", **label_style).grid(row=2, column=0, sticky="w", padx=10, pady=10)
entry_nota1 = tk.Entry(root, **entry_style)
entry_nota1.grid(row=2, column=1, sticky="w", padx=10, pady=10)

tk.Label(root, text="nota 2", **label_style).grid(row=3, column=0, sticky="w",padx=10, pady=10)
entry_nota2 = tk.Entry(root, **entry_style)
entry_nota2.grid(row=3, column=1, sticky="w",padx=10, pady=10)

tk.Label(root, text="nome novo", **label_style).grid(row=4, column=0, sticky="w",padx=10, pady=10)
entry_novonome = tk.Entry(root, **entry_style)
entry_novonome.grid(row=4, column=1, sticky="w",padx=10, pady=10)

btn_salvar = tk.Button(root, text="Cadastrar", bg="#DB8DD0", command=cadastraraluno, font=("Arial", 12, "bold"))
btn_salvar.grid(row=5, column=0, columnspan=2)

btn_listar = tk.Button(root, text="Listar", bg="#DB8DD0", command=listaralunos, font=("Arial", 12, "bold"))
btn_listar.grid(row=6, column=0, columnspan=2)

listbox = tk.Listbox(root, width=50, height=20)
listbox.grid(row=9, column=0, columnspan=2, padx=10, pady=10)

btn_deletar = tk.Button(root, text="Deletar", background="red", command=deltodos, font=("Arial", 12, "bold"))
btn_deletar.grid(row=7,column=0, columnspan=2)

btn_att = tk.Button(root, text="Atualizar", background="red", command=attnome, font=("Arial", 12, "bold"))
btn_att.grid(row=8,column=0, columnspan=2)



root.mainloop()