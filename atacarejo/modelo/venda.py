from datetime import datetime

from modelo.excecoes import ValorInvalidoError


class ItemVenda:
    def __init__(self, produto, quantidade):
        self.produto = produto
        self.quantidade = quantidade
        # TODO: chamar calcular_valor para validar a quantidade

    def subtotal(self):
        pass

    def __str__(self):
        pass


class Venda:
    FORMAS_PAGAMENTO = ("Dinheiro", "Cartão", "Pix")

    def __init__(self, numero):
        self.numero = numero
        self.data = datetime.now().strftime("%d/%m/%Y %H:%M")
        self.forma_pagamento = self.FORMAS_PAGAMENTO[0]
        self.itens = []

    def adicionar_item(self, produto, q):
        # TODO: criar o ItemVenda aqui dentro (composição) e guardar em itens
        pass

    def remover_item(self, posicao):
        pass

    def definir_pagamento(self, forma):
        # TODO: ValorInvalidoError se a forma não estiver em FORMAS_PAGAMENTO
        pass

    def total_bruto(self):
        pass

    def desconto(self):
        # TODO: 5% só no Pix
        pass

    def total(self):
        pass

    def para_linha(self):
        # TODO: numero;data;forma_pagamento;total;quantidade (confira no exemplo do PDF)
        pass
