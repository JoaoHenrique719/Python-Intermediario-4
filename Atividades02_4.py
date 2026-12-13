#  Crie uma tela com uma caixa de texto para o usuário digitar quantas moedas de ouro ele tem.
#  Ao clicar no botão "Dobrar Tesouro", converta o valor digitado para número inteiro usando int(),
#  multiplique por 2 e exiba na tela: "Você agora tem [resultado] moedas!". 

import tkinter as tk

def dobrar_tesouro():
    moedas = int(entry_moedas.get())
    resultado = moedas * 2
    label_resultado.config(text=f"Você agora tem {resultado} moedas!")

janela = tk.Tk()
janela.title("Tesouro do Herói")
janela.geometry("350x200")

tk.Label(janela, text="Quantas moedas de ouro você tem?").pack(pady=(15, 0))
entry_moedas = tk.Entry(janela, width=30)
entry_moedas.pack()

tk.Button(janela, text="Dobrar Tesouro", command=dobrar_tesouro).pack(pady=15)

label_resultado = tk.Label(janela, text="", font=("Arial", 12, "bold"))
label_resultado.pack()

janela.mainloop()