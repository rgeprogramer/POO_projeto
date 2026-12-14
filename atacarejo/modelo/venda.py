# Usado para pegar a data e a hora da venda
from datetime import datetime

from modelo.excecoes import ValorInvalidoError


# Um produto e a quantidade dele dentro da venda
class ItemVenda:
    def __init__(self, produto, quantidade):
        # Associação: o item guarda uma referência ao produto
        self.produto = produto
        self.quantidade = quantidade
        # Valida a quantidade já na criação (lança erro se for inválida)
        produto.calcular_valor(quantidade)

    # Valor do item, com o preço certo para a quantidade
    def subtotal(self):
        return self.produto.calcular_valor(self.quantidade)

    # Texto mostrado na lista de itens
    def __str__(self):
        valor = f"{self.subtotal():.2f}".replace(".", ",")
        return f"{self.quantidade} x {self.produto.get_nome()} - R$ {valor}"


class Venda:
    # Tupla: as formas de pagamento não mudam
    FORMAS_PAGAMENTO = ("Dinheiro", "Cartão", "Pix")

    def __init__(self, numero):
        self.numero = numero
        # Data e hora atuais, no formato dia/mês/ano hora:minuto
        self.data = datetime.now().strftime("%d/%m/%Y %H:%M")
        # Começa com a primeira forma da tupla
        self.forma_pagamento = self.FORMAS_PAGAMENTO[0]
        # Lista com os itens da venda
        self.itens = []

    def adicionar_item(self, produto, q):
        # Composição: a venda cria o seu próprio item
        item = ItemVenda(produto, q)
        self.itens.append(item)

    # Remove o item pela posição na lista (começa em 0)
    def remover_item(self, posicao):
        self.itens.pop(posicao)

    def definir_pagamento(self, forma):
        # Só aceita formas que estão na tupla
        if forma not in self.FORMAS_PAGAMENTO:
            raise ValorInvalidoError(
                forma, f"Forma de pagamento inválida: {forma}")
        self.forma_pagamento = forma

    # Soma dos subtotais, sem desconto
    def total_bruto(self):
        soma = 0
        for item in self.itens:
            soma += item.subtotal()
        return soma

    # Valor do desconto em reais
    def desconto(self):
        # Só o Pix tem 5% de desconto
        if self.forma_pagamento == "Pix":
            return self.total_bruto() * 0.05
        return 0

    # Valor final a pagar
    def total(self):
        return self.total_bruto() - self.desconto()

    # Linha gravada no vendas.txt: numero;data;forma;total;quantidade de itens
    def para_linha(self):
        # round deixa o total com no máximo 2 casas
        total = round(self.total(), 2)
        return (f"{self.numero};{self.data};{self.forma_pagamento};"
                f"{total};{len(self.itens)}")
