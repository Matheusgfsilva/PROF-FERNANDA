import tkinter as tk
from PIL import Image, ImageTk 

root = tk.Tk()
root.title("Produtos")
root.geometry("500x500")

root.configure(background="#fefae0")
label_style =  {"background":"#fefae0", "fg":"#000000", "font":("Arial", 12, "bold")} #bold = negrito
entry_style = {"bg":"#004e89", "fg":"#ffffff"}

caminho = r"/Users/matheusgomes/Documents/PROF FERNANDA/logo-academico-novo-completo (1).gif"
img_original = Image.open(caminho)
img_redimensionar = img_original.resize((500,250))
imagem = ImageTk.PhotoImage(img_redimensionar)
label_imagem = tk.Label(root, image = imagem, bg="#fefae0")
label_imagem.grid(row=0, column=2, rowspan=10, padx=10, pady=10,)

tk.Label(root, text="Produto", ** label_style).grid(row=0, column=0, padx=10, pady=10)
entry_produto = tk.Entry(root, **entry_style).grid(row=0, column=1, padx=10, pady=10)
tk.Label(root, text="Preço", **label_style).grid(row=1, column=0, padx=10, pady=10)
entry_preco = tk.Entry(root, **entry_style).grid(row=1, column=1, padx=10, pady=10)
tk.Label(root, text="Quantidade", **label_style).grid(row=2, column=0, padx=10, pady=10)
entry_quantidade = tk.Entry(root, **entry_style).grid(row=2, column=1, padx=10, pady=10)

btn_salvar = tk.Button(root, text="Salvar", bg="#ffe642", fg="black", font=("Arial", 12, "bold"))
btn_salvar.grid(row=4, column=0, padx=10, pady=10)
root.mainloop()