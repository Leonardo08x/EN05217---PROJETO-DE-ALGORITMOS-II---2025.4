class No:
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None
        self.pai = None
        self.altura = 1
    def valor_guardado(self):
        print(f'Valor guardado no nó: {self.valor}')
        print(f'Altura do nó: {self.altura}')
        print(f'valor do nó a esquerda: {self.esquerda.valor if self.esquerda else None}')
        print(f'valor do nó a direita: {self.direita.valor if self.direita else None}')
        print(f'valor do nó pai: {self.pai.valor if self.pai else None}')