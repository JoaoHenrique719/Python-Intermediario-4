#  Defina no início do código uma variável ouro = 50. Na janela, coloque um campo para o Nome do Item (texto) 
#  e outro para o Preço do Item (número inteiro). Ao clicar em "Comprar", converta o preço com int()
#  e verifique com if/else: se o ouro for suficiente, mostre "Você comprou [Item]! Ouro restante: [ouro - preco]";
#  senão, mostre "Ouro insuficiente para comprar [Item]!". 

import tkinter as tk

ouro = 50

def comprar():
    global ouro
    item = entry_item.get()
    preco = int(entry_preco.get())

    if ouro >= preco:
        ouro -= preco
        label_resultado.config(text=f"Você comprou {item}! Ouro restante: {ouro}", fg="green")
    else:
        label_resultado.config(text=f"Ouro insuficiente para comprar {item}!", fg="red")

janela = tk.Tk()
janela.title("Loja do Aventureiro")
janela.geometry("400x250")

tk.Label(janela, text="Nome do Item:").pack(pady=(15, 0))
entry_item = tk.Entry(janela, width=30)
entry_item.pack()

tk.Label(janela, text="Preço do Item (número inteiro):").pack(pady=(10, 0))
entry_preco = tk.Entry(janela, width=30)
entry_preco.pack()

tk.Button(janela, text="Comprar", command=comprar).pack(pady=15)

label_resultado = tk.Label(janela, text="", font=("Arial", 12, "bold"), wraplength=360)
label_resultado.pack()

janela.mainloop()