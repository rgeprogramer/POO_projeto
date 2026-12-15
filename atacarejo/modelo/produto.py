# ABC e abstractmethod servem para criar a classe abstrata
from abc import ABC, abstractmethod

from modelo.excecoes import QuantidadeInvalidaError, ValorInvalidoError


# Classe abstrata: não pode ser criada direto, só pelas filhas
class Produto(ABC):
    def __init__(self, codigo, nome, preco):
        # Atributos privados (__): só a própria classe acessa direto
        self.__codigo = codigo
        self.__nome = nome
        # Usa o set_preco para já validar o preço
        self.set_preco(preco)

    # Métodos para ler os atributos privados
    def get_codigo(self):
        return self.__codigo

    def get_nome(self):
        return self.__nome

    def get_preco(self):
        return self.__preco

    def set_preco(self, novo):
        # Primeiro testa se é número; só depois compara com zero
        if not isinstance(novo, (int, float)) or novo <= 0:
            raise ValorInvalidoError(novo, f"Preço inválido: {novo}")
        # Só chega aqui se o preço for válido
        self.__preco = novo

    # Cada filha é obrigada a ter o seu próprio cálculo
    @abstractmethod
    def calcular_valor(self, q):
        pass

    # Cada filha informa o seu tipo
    @abstractmethod
    def tipo(self):
        pass

    # Linha gravada no produtos.txt, com os campos separados por ;
    def para_linha(self):
        return f"{self.__codigo};{self.__nome};{self.__preco};{self.tipo()}"

    # Texto mostrado na tela
    def __str__(self):
        # Formata com 2 casas e troca o ponto por vírgula
        preco = f"{self.__preco:.2f}".replace(".", ",")
        return f"{self.__codigo} - {self.__nome} - R$ {preco}"


# Herança: ProdutoVarejo é um Produto
class ProdutoVarejo(Produto):
    def calcular_valor(self, q):
        # A quantidade precisa ser um inteiro de no mínimo 1
        if not isinstance(q, int) or q < 1:
            raise QuantidadeInvalidaError(q)
        # Varejo: preço único
        return self.get_preco() * q

    def tipo(self):
        return "varejo"



class ProdutoAtacado(Produto):
    
    QTD_ATACADO = 6

    def __init__(self, codigo, nome, preco, preco_atacado):
        
        super().__init__(codigo, nome, preco)
        
        if not isinstance(preco_atacado, (int, float)) or preco_atacado <= 0:
            raise ValorInvalidoError(
                preco_atacado, f"Preço de atacado inválido: {preco_atacado}")
        
        if preco_atacado >= preco:
            raise ValorInvalidoError(
                preco_atacado,
                f"Preço de atacado inválido: {preco_atacado} "
                f"(precisa ser menor que {preco})")
        self.__preco_atacado = preco_atacado

    
    def calcular_valor(self, q):
        
        if not isinstance(q, int) or q < 1:
            raise QuantidadeInvalidaError(q)
        
        if q >= self.QTD_ATACADO:
            return self.__preco_atacado * q
        
        return self.get_preco() * q

    def tipo(self):
        return "atacado"

    def para_linha(self):
        
        return f"{super().para_linha()};{self.__preco_atacado}"
