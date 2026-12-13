#  Crie uma janela com duas caixas de texto (Entry): uma para o Nome do Herói e outra para a Classe ex.
# :Mago, Guerreiro, Arqueiro. Ao clicar no botão "Gerar Crachá", o sistema deve juntar os dois textos usando
#  f-string  e exibir na tela: "Herói: [Nome]  | Classe: [Classe]". 

import tkinter as tk

def gerar_cracha():
    nome = entry_nome.get()
    classe = entry_classe.get()
    label_resultado.config(text=f"Herói: {nome} | Classe: {classe}")

janela = tk.Tk()
janela.title("Crachá do Herói")
janela.geometry("350x250")

tk.Label(janela, text="Nome do Herói:").pack(pady=(15, 0))
entry_nome = tk.Entry(janela, width=30)
entry_nome.pack()

tk.Label(janela, text="Classe (Mago, Guerreiro, Arqueiro...):").pack(pady=(10, 0))
entry_classe = tk.Entry(janela, width=30)
entry_classe.pack()

tk.Button(janela, text="Gerar Crachá", command=gerar_cracha).pack(pady=15)

label_resultado = tk.Label(janela, text="", font=("Arial", 12, "bold"))
label_resultado.pack()

janela.mainloop()