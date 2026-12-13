#  Crie uma lista vazia fila = [] no início do programa. Na janela, coloque uma caixa de texto para o Nome do Aluno
#  e um botão "Entrar na Fila". A cada clique, pegue o nome, adicione na lista com fila.append(nome), limpe a caixa 
#  de texto usando campo_nome.delete(0, tk.END) e exiba no Label o total de pessoas (len(fila)) e os nomes que estão
#  na fila. 

import tkinter as tk

fila = []

def entrar_na_fila():
    nome = campo_nome.get()
    fila.append(nome)
    campo_nome.delete(0, tk.END)
    label_resultado.config(
        text=f"Total na fila: {len(fila)}\nNomes: {', '.join(fila)}"
    )

janela = tk.Tk()
janela.title("Fila da Cantina")
janela.geometry("400x250")

tk.Label(janela, text="Nome do Aluno:").pack(pady=(15, 0))
campo_nome = tk.Entry(janela, width=30)
campo_nome.pack()

tk.Button(janela, text="Entrar na Fila", command=entrar_na_fila).pack(pady=15)

label_resultado = tk.Label(janela, text="", font=("Arial", 12, "bold"), wraplength=360)
label_resultado.pack()

janela.mainloop()
