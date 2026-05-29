import tkinter as tk
from conta import Conta
import json

def cadastrar():
    print("Cliente cadastrado com sucesso!")
    conta = Conta(input_titular.get(), input_agencia.get(), input_cpf.get()) # chamando a classe : Conta()
    label_resposta.configure(text=f"Cadastrado com sucesso! \nOlá, {conta.titular}!:) \nAgência: {conta.agencia} \nConta: {conta.numero} \nSaldo: {conta.saldo} \nSenha: {conta.senha} \nChaves pix: {conta.chavepix}")
    # abrir o clientes.json
    with open("clientes.json", "r") as clientes_r:
        clientes = json.load(clientes_r)
    # append do cliente novo
    clientes.append({
        "titular": conta.titular,
        "agencia": conta.agencia,
        "numero": conta.numero,
        "cpf": conta.cpf,
        "saldo": conta.saldo,
        "senha": conta.senha,
        "chavepix": conta.chavepix
    })
    # salvar o arquivo json atualizado
    with open("clientes.json", "w") as clientes_w:
        json.dump(clientes, clientes_w, indent=4)

app = tk.Tk()
app.title("Banco DSC - Gerente")
app.geometry("450x500")


titulo = tk.Label(app, text="Cadastro de clientes", font=("Arial", 14, "bold"))
titulo.pack(pady=20)

#AGÊNCIA
label_agencia = tk.Label(app, text="Agência")
label_agencia.pack(pady=5) # pack para aparecer na tela
input_agencia = tk.Entry(app)
input_agencia.pack()
#TITULAR
label_titular = tk.Label(app, text="Titular")
label_titular.pack(pady=5)
input_titular = tk.Entry(app)
input_titular.pack()
#CPF
label_cpf = tk.Label(app, text="CPF")
label_cpf.pack(pady=5)
input_cpf = tk.Entry(app)
input_cpf.pack()
#ENVIAR
botao = tk.Button(app, text="Cadastrar", command=cadastrar)
botao.pack(pady=10)
#RESPOSTA
label_resposta = tk.Label(app, anchor="center", text="")
label_resposta.pack(pady=5)

app.mainloop()
