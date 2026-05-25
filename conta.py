import random
class Conta: # é um modelo
    # método construtor
    def __init__(self, titular, agencia, numero, cpf): 
        self.__titular = titular # __ para privatizar
        self.__agencia = agencia 
        self.__numero = f"{random.randint(1000, 9999)}-{random.randint(1, 9)}"
        self.__cpf = cpf
        self.__saldo = 0 #saldo inicia zerado
        self.__senha = random.randint(100000, 999999) # sorteio para 6 digitos
        self.__chavepix = []

    # Encapsulamento (getters e setters)
    @property #get
    def titular(self):
        return self.__titular
    @titular.setter #set
    def titular(self, novo_nome):
        self.__titular = novo_nome
    @property
    def agencia(self):
        return self.__agencia
    @property #get
    def numero(self):
        return self.__numero
    @property
    def cpf(self):
        return self.__cpf
    @property #get
    def saldo(self):
        return self.__saldo
    @property
    def chavepix(self):
        return self.__chavepix
    
    #teste
    @property
    def senha(self):
        return self.__senha

    # métodos da classe
    def extrato(self):
        print(f"O saldo da {self.__titular} é R${self.__saldo}")
    
    def deposito(self, valor):
        if valor > 0:
            self.__saldo = self.__saldo + valor
            print("Deposito efetuado com sucesso!")
        else:
            print("Não foi possível depositar")

    def saque(self, valor):
        if valor <= self.__saldo and valor > 0:
            self.__saldo = self.__saldo - valor
            print("Saque efetuado!")
        else:
            print("Não foi possível sacar")
    
    def transferir(self, valor, conta_destino):
        if valor <= self.__saldo and valor > 0:
            self.saque(valor) # usar as funções já criadas
            conta_destino.deposito(valor)
            print(f'Trasferência de R${valor} realizada com sucesso')
        else:
            ("Não foi possível transferir")
