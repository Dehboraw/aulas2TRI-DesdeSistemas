import tkinter as tk 
from conta import Conta
import json

def login():
    with open("clientes.json", "r") as clientes_r:
        clientes = json.load(clientes_r)
    if input_cpf.get() == clientes.cpf and input_senha.get()== clientes.senha:
            label_resposta.configure(text="Login realizado com sucesso!", fg="green")
    else:
            label_resposta.configure(text="Falha no login", fg="red")


app = tk.Tk()
app.title("Tela") 
app.geometry("400x300") #tamanho

#EMAIL
label_cpf = tk.Label(app, text="CPF")
label_cpf.pack(pady=5) # pack para aparecer na tela
input_cpf = tk.Entry(app)
input_cpf.pack()
#SENHA
label_senha = tk.Label(app, text="Senha")
label_senha.pack(pady=5) # pack para aparecer na tela
input_senha = tk.Entry(app, show="*")
input_senha.pack()
#ENVIAR
botao = tk.Button(app, text="Enviar", command=login)
botao.pack(pady=10)
#RESPOSTA
label_resposta = tk.Label(app, text="")
label_resposta.pack(pady=5)

app.mainloop() #executar a tela em laço infinito

#acho q eu não sei fazer mais nada ksksksks
