class Quarto:
    def __init__(self, numero, tipo, valorD):
        self.numero = numero
        self.tipo = tipo
        self.__valorD = valorD
        self.disp = True

    
    def exibir_detalhes(self):
        print(f"INFORMAÇÕES\nNumero do quarto: {self.numero}\nTipo: {self.tipo}\nValor da diária: {self.__valorD}\nDisponibilidade: {self.disp}")

    def reservar(self):
        if self.disp == True:
            self.disp = False
            print(f"O quarto {self.numero} foi reservado!")
        else:
            print("Não é possível reservar esse quarto")
    
    def liberar(self):
        if self.disp == False:
            self.disp = True
            print(f"O quarto {self.numero} está disponível!")
        else:
            print("O quarto já está liberado!")

    def alterar_preco(self, novoPreco):
        self.__valorD = novoPreco
        print("O preço da diária foi alterado para", novoPreco)