#  Monte uma janela com duas caixas para Nota 1 e Nota 2. Ao clicar em "Ver Resultado", converta ambas com float(), 
#  calcule a média (nota1 + nota2) / 2 e exiba a média junto com o status: "Aprovado" (média >= 7.0),
#  "Recuperação" (média >= 5.0) ou "Reprovado" (média < 5.0) 

import tkinter as tk

def ver_resultado():
    nota1 = float(entry_nota1.get())
    nota2 = float(entry_nota2.get())
    media = (nota1 + nota2) / 2

    if media >= 7.0:
        status = "Aprovado"
    elif media >= 5.0:
        status = "Recuperação"
    else:
        status = "Reprovado"

    label_resultado.config(text=f"Média: {media:.2f} - {status}")

janela = tk.Tk()
janela.title("Boletim")
janela.geometry("350x250")

tk.Label(janela, text="Nota 1:").pack(pady=(15, 0))
entry_nota1 = tk.Entry(janela, width=30)
entry_nota1.pack()

tk.Label(janela, text="Nota 2 (use ponto, ex: 7.5):").pack(pady=(10, 0))
entry_nota2 = tk.Entry(janela, width=30)
entry_nota2.pack()

tk.Button(janela, text="Ver Resultado", command=ver_resultado).pack(pady=15)

label_resultado = tk.Label(janela, text="", font=("Arial", 12, "bold"))
label_resultado.pack()

janela.mainloop()