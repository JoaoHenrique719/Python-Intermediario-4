#  Monte uma janela com duas caixas de entrada: Dinheiro entregue e Preço do lanche (lembre-se de usar ponto 
#  . nos centavos, como 10.50). Ao clicar em "Calcular Troco", converta os dois valores com float(), faça a subtração
#  (dinheiro - preco) e mostre o troco formatado com duas casas decimais (:.2f). 

import tkinter as tk

def calcular_troco():
    dinheiro = float(entry_dinheiro.get())
    preco = float(entry_preco.get())
    troco = dinheiro - preco
    label_resultado.config(text=f"Troco: R$ {troco:.2f}")

janela = tk.Tk()
janela.title("Caixa da Lanchonete")
janela.geometry("350x250")

tk.Label(janela, text="Dinheiro entregue:").pack(pady=(15, 0))
entry_dinheiro = tk.Entry(janela, width=30)
entry_dinheiro.pack()

tk.Label(janela, text="Preço do lanche (use ponto, ex: 10.50):").pack(pady=(10, 0))
entry_preco = tk.Entry(janela, width=30)
entry_preco.pack()

tk.Button(janela, text="Calcular Troco", command=calcular_troco).pack(pady=15)

label_resultado = tk.Label(janela, text="", font=("Arial", 12, "bold"))
label_resultado.pack()

janela.mainloop()