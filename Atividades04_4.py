#  Crie uma janela com dois campos: o Nome do Ataque (texto) e o Dano Base (número inteiro).
#  Quando o usuário clicar em "Atacar Chefão", converta o dano com int(), multiplique por 3 usando
#  a "Estrela Ninja" (*) e mostre a frase completa: "O golpe [Ataque] causou [dano_total] de dano crítico!". 

import tkinter as tk

def atacar_chefao():
    ataque = entry_ataque.get()
    dano_base = int(entry_dano.get())
    dano_total = dano_base * 3
    label_resultado.config(text=f"O golpe {ataque} causou {dano_total} de dano crítico!")

janela = tk.Tk()
janela.title("Batalha contra o Chefão")
janela.geometry("400x250")

tk.Label(janela, text="Nome do Ataque:").pack(pady=(15, 0))
entry_ataque = tk.Entry(janela, width=30)
entry_ataque.pack()

tk.Label(janela, text="Dano Base (número inteiro):").pack(pady=(10, 0))
entry_dano = tk.Entry(janela, width=30)
entry_dano.pack()

tk.Button(janela, text="Atacar Chefão", command=atacar_chefao).pack(pady=15)

label_resultado = tk.Label(janela, text="", font=("Arial", 12, "bold"), wraplength=360)
label_resultado.pack()

janela.mainloop()