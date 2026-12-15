
from datetime import datetime

from modelo.excecoes import ValorInvalidoError



class ItemVenda:
    def __init__(self, produto, quantidade):
        
        self.produto = produto
        self.quantidade = quantidade
        
        produto.calcular_valor(quantidade)

    
    def subtotal(self):
        return self.produto.calcular_valor(self.quantidade)

    
    def __str__(self):
        valor = f"{self.subtotal():.2f}".replace(".", ",")
        return f"{self.quantidade} x {self.produto.get_nome()} - R$ {valor}"


class Venda:
    
    FORMAS_PAGAMENTO = ("Dinheiro", "Cartão", "Pix")

    def __init__(self, numero):
        self.numero = numero
        
        self.data = datetime.now().strftime("%d/%m/%Y %H:%M")
        
        self.forma_pagamento = self.FORMAS_PAGAMENTO[0]
        
        self.itens = []

    def adicionar_item(self, produto, q):
        
        item = ItemVenda(produto, q)
        self.itens.append(item)

    
    def remover_item(self, posicao):
        self.itens.pop(posicao)

    def definir_pagamento(self, forma):
        
        if forma not in self.FORMAS_PAGAMENTO:
            raise ValorInvalidoError(
                forma, f"Forma de pagamento inválida: {forma}")
        self.forma_pagamento = forma

    
    def total_bruto(self):
        soma = 0
        for item in self.itens:
            soma += item.subtotal()
        return soma

    
    def desconto(self):
        
        if self.forma_pagamento == "Pix":
            return self.total_bruto() * 0.05
        return 0

    
    def total(self):
        return self.total_bruto() - self.desconto()

    
    def para_linha(self):
        
        total = round(self.total(), 2)
        return (f"{self.numero};{self.data};{self.forma_pagamento};"
                f"{total};{len(self.itens)}")
