#  Crie uma janela sem caixas de digitação, contendo um placar inicial "Pontos de XP: 0" e dois botões:
#  + (soma 1 ponto) e - (diminui 1 ponto). Use uma variável pontos = 0 fora das funções 
#  (com global pontos dentro delas) para atualizar o placar a cada clique. 

import tkinter as tk

pontos = 0

def somar():
    global pontos
    pontos += 1
    label_placar.config(text=f"Pontos de XP: {pontos}")

def diminuir():
    global pontos
    pontos -= 1
    label_placar.config(text=f"Pontos de XP: {pontos}")

janela = tk.Tk()
janela.title("Placar de XP")
janela.geometry("300x200")

label_placar = tk.Label(janela, text="Pontos de XP: 0", font=("Arial", 16, "bold"))
label_placar.pack(pady=20)

tk.Button(janela, text="+", width=8, command=somar).pack(pady=5)
tk.Button(janela, text="-", width=8, command=diminuir).pack(pady=5)

janela.mainloop()