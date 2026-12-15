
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
        
        if not isinstance(novo, (int, float)) or novo <= 0:
            raise ValorInvalidoError(novo, f"Preço inválido: {novo}")
       
        self.__preco = novo

  
    @abstractmethod
    def calcular_valor(self, q):
        pass

    
    @abstractmethod
    def tipo(self):
        pass

   
    def para_linha(self):
        return f"{self.__codigo};{self.__nome};{self.__preco};{self.tipo()}"

  
    def __str__(self):
        
        preco = f"{self.__preco:.2f}".replace(".", ",")
        return f"{self.__codigo} - {self.__nome} - R$ {preco}"



class ProdutoVarejo(Produto):
    def calcular_valor(self, q):
        
        if not isinstance(q, int) or q < 1:
            raise QuantidadeInvalidaError(q)
        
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
