class Livro: # class para criar uma conta
    def __init__(self, titulo, autor, ano, sinopse):
        self.titulo = titulo
        self.autor = autor
        self.ano = ano
        self.sinopse = sinopse
        self.__downloads = 0
        
    @property
    def donwloads(self):
        return self.__downloads
   
    def exibir(self):
        print(f' Título: {self.titulo}\n Autor: {self.autor}\n Ano de publicação: {self.ano}\n Sinopse: {self.sinopse}\nDownloads: {self.__downloads}')

    def baixar(self):
        self.__downloads +=1



        
        