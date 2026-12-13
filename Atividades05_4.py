#  Faça uma janela que peça o Nome da pessoa (texto) e a Idade em anos (número).
#  Ao clicar no botão "Calcular", converta a idade com int(), multiplique por 365 e exiba no Label:
#  "[Nome], você já viveu aproximadamente [dias] dias!". 

import tkinter as tk

def calcular():
    nome = entry_nome.get()
    idade = int(entry_idade.get())
    dias = idade * 365
    label_resultado.config(text=f"{nome}, você já viveu aproximadamente {dias} dias!")

janela = tk.Tk()
janela.title("Calculadora de Dias Vividos")
janela.geometry("400x250")

tk.Label(janela, text="Nome:").pack(pady=(15, 0))
entry_nome = tk.Entry(janela, width=30)
entry_nome.pack()

tk.Label(janela, text="Idade (em anos):").pack(pady=(10, 0))
entry_idade = tk.Entry(janela, width=30)
entry_idade.pack()

tk.Button(janela, text="Calcular", command=calcular).pack(pady=15)

label_resultado = tk.Label(janela, text="", font=("Arial", 12, "bold"), wraplength=360)
label_resultado.pack()

janela.mainloop()