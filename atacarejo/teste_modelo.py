from modelo.atacarejo import Atacarejo
from modelo.excecoes import (ProdutoDuplicadoError, ProdutoNaoEncontradoError,
                             QuantidadeInvalidaError, ValorInvalidoError,
                             VendaVaziaError)
from modelo.produto import ProdutoAtacado, ProdutoVarejo
from modelo.venda import Venda


def main():
    # Cria um produto de cada tipo
    arroz = ProdutoVarejo("P01", "Arroz 1 kg", 6.5)
    oleo = ProdutoAtacado("P02", "Óleo 900 ml", 8.9, 7.49)
    print(arroz)
    print(oleo)
    print(arroz.para_linha())
    print(oleo.para_linha())

    # Confere os cálculos (:.2f mostra 2 casas)
    print(f"3 arroz: {arroz.calcular_valor(3):.2f}")  # esperado 19.50
    print(f"5 óleos: {oleo.calcular_valor(5):.2f}")   # esperado 44.50
    print(f"6 óleos: {oleo.calcular_valor(6):.2f}")   # esperado 44.94

    # Monta uma venda e confere o desconto do Pix
    venda = Venda(1)
    venda.adicionar_item(arroz, 3)
    venda.adicionar_item(oleo, 6)
    for item in venda.itens:
        print(item)
    print(f"Total: {venda.total():.2f}")          # esperado 64.44
    venda.definir_pagamento("Pix")
    print(f"Desconto: {venda.desconto():.2f}")    # esperado 3.22
    print(f"Total no Pix: {venda.total():.2f}")   # esperado 61.22
    print(venda.para_linha())

    # ValorInvalidoError: preço negativo
    try:
        ProdutoVarejo("P99", "Teste", -1)
    except ValorInvalidoError as erro:
        print(erro)

    # ValorInvalidoError: atacado maior que o preço normal
    try:
        ProdutoAtacado("P99", "Teste", 8.9, 9.5)
    except ValorInvalidoError as erro:
        print(erro)

    # ValorInvalidoError: forma de pagamento que não existe
    try:
        venda.definir_pagamento("Fiado")
    except ValorInvalidoError as erro:
        print(erro)

    # QuantidadeInvalidaError: quantidade fracionada
    try:
        arroz.calcular_valor(1.5)
    except QuantidadeInvalidaError as erro:
        print(erro)

    # Os três testes abaixo dependem do atacarejo.py estar pronto
    loja = Atacarejo("Atacarejo Bom Preço")

    # ProdutoDuplicadoError: mesmo produto cadastrado duas vezes
    try:
        loja.cadastrar_produto(arroz)
        loja.cadastrar_produto(arroz)
    except ProdutoDuplicadoError as erro:
        print(erro)

    # ProdutoNaoEncontradoError: código que não existe
    try:
        loja.buscar_produto("X00")
    except ProdutoNaoEncontradoError as erro:
        print(erro)

    # VendaVaziaError: finalizar venda sem itens
    try:
        loja.registrar_venda(Venda(2))
    except VendaVaziaError as erro:
        print(erro)


# Só executa quando este arquivo é rodado direto
if __name__ == "__main__":
    main()
