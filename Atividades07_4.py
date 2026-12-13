# Crie uma tela que peça o Nome e a Idade do aluno. Ao clicar em "Verificar Acesso",
#  converta a idade com int() e use if idade >= 14: para mostrar "Acesso liberado, [Nome]!"
#  com letra verde (fg="green"); caso contrário (else:), mostre "Acesso negado, [Nome]! Idade mínima:
#  14 anos." com letra vermelha (fg="red"). 

import tkinter as tk

def verificar_acesso():
    nome = entry_nome.get()
    idade = int(entry_idade.get())

    if idade >= 14:
        label_resultado.config(text=f"Acesso liberado, {nome}!", fg="green")
    else:
        label_resultado.config(text=f"Acesso negado, {nome}! Idade mínima: 14 anos.", fg="red")

janela = tk.Tk()
janela.title("Controle de Acesso")
janela.geometry("400x250")

tk.Label(janela, text="Nome do aluno:").pack(pady=(15, 0))
entry_nome = tk.Entry(janela, width=30)
entry_nome.pack()

tk.Label(janela, text="Idade:").pack(pady=(10, 0))
entry_idade = tk.Entry(janela, width=30)
entry_idade.pack()

tk.Button(janela, text="Verificar Acesso", command=verificar_acesso).pack(pady=15)

label_resultado = tk.Label(janela, text="", font=("Arial", 12, "bold"), wraplength=360)
label_resultado.pack()

janela.mainloop()