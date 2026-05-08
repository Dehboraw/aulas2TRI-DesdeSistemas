class Conta:
    # método construtor
    def __init__(self, titular, agencia, numero): 
        self.__titular = titular # __ para privatizar
        self.__agencia = agencia
        self.__numero = numero
        self.__saldo = 0 #saldo inicia zerado
    
    def extrato(self):
        print(f"O saldo da {self.__titular} é {self.__saldo}")
    
    def deposito(self, valor):
        self.__saldo = self.__saldo + valor
        print("Deposito efetuado com sucesso!")

    def saque(self, valor):
        if (valor <= self.__saldo and valor > 0):
            self.__saldo = self.__saldo - valor
            print("Saque efetuado!")
        else:
            print("Não foi possível sacar")
        
