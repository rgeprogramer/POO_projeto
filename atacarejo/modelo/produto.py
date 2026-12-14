from abc import ABC, abstractmethod

from modelo.excecoes import QuantidadeInvalidaError, ValorInvalidoError


class Produto(ABC):
    def __init__(self, codigo, nome, preco):
        self.__codigo = codigo
        self.__nome = nome
        self.set_preco(preco)

    def get_codigo(self):
        return self.__codigo

    def get_nome(self):
        return self.__nome

    def get_preco(self):
        return self.__preco

    def set_preco(self, novo):
        # TODO: ValorInvalidoError se não for número ou for <= 0
        # TODO: guardar em self.__preco
        pass

    @abstractmethod
    def calcular_valor(self, q):
        pass

    @abstractmethod
    def tipo(self):
        pass

    def para_linha(self):
        # TODO: codigo;nome;preco;tipo
        pass

    def __str__(self):
        # TODO: texto que aparece na lista e no combo
        pass


class ProdutoVarejo(Produto):
    def calcular_valor(self, q):
        # TODO: QuantidadeInvalidaError se q não for inteiro >= 1
        # TODO: preço x q
        pass

    def tipo(self):
        return "varejo"


class ProdutoAtacado(Produto):
    QTD_ATACADO = 6

    def __init__(self, codigo, nome, preco, preco_atacado):
        super().__init__(codigo, nome, preco)
        # TODO: ValorInvalidoError se preco_atacado não for menor que o preço normal
        self.__preco_atacado = preco_atacado

    def calcular_valor(self, q):
        # TODO: QuantidadeInvalidaError se q não for inteiro >= 1
        # TODO: a partir de QTD_ATACADO usa o preço de atacado
        pass

    def tipo(self):
        return "atacado"

    def para_linha(self):
        # TODO: igual à linha do Produto, com o preço de atacado no final
        pass
