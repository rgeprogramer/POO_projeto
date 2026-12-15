from modelo.atacarejo import Atacarejo
from modelo.excecoes import (ProdutoDuplicadoError, ProdutoNaoEncontradoError,
                             QuantidadeInvalidaError, ValorInvalidoError,
                             VendaVaziaError)
from modelo.produto import ProdutoAtacado, ProdutoVarejo
from modelo.venda import Venda


def main():
    
    arroz = ProdutoVarejo("P01", "Arroz 1 kg", 6.5)
    oleo = ProdutoAtacado("P02", "Óleo 900 ml", 8.9, 7.49)
    print(arroz)
    print(oleo)
    print(arroz.para_linha())
    print(oleo.para_linha())

    
    print(f"3 arroz: {arroz.calcular_valor(3):.2f}")  
    print(f"5 óleos: {oleo.calcular_valor(5):.2f}")   
    print(f"6 óleos: {oleo.calcular_valor(6):.2f}")   


    venda = Venda(1)
    venda.adicionar_item(arroz, 3)
    venda.adicionar_item(oleo, 6)
    for item in venda.itens:
        print(item)
    print(f"Total: {venda.total():.2f}")         
    venda.definir_pagamento("Pix")
    print(f"Desconto: {venda.desconto():.2f}")    
    print(f"Total no Pix: {venda.total():.2f}")   
    print(venda.para_linha())

    
    try:
        ProdutoVarejo("P99", "Teste", -1)
    except ValorInvalidoError as erro:
        print(erro)

    
    try:
        ProdutoAtacado("P99", "Teste", 8.9, 9.5)
    except ValorInvalidoError as erro:
        print(erro)

    
    try:
        venda.definir_pagamento("Fiado")
    except ValorInvalidoError as erro:
        print(erro)

    
    try:
        arroz.calcular_valor(1.5)
    except QuantidadeInvalidaError as erro:
        print(erro)

    
    loja = Atacarejo("Atacarejo Bom Preço")

    
    try:
        loja.cadastrar_produto(arroz)
        loja.cadastrar_produto(arroz)
    except ProdutoDuplicadoError as erro:
        print(erro)

    
    try:
        loja.buscar_produto("X00")
    except ProdutoNaoEncontradoError as erro:
        print(erro)

    
    try:
        loja.registrar_venda(Venda(2))
    except VendaVaziaError as erro:
        print(erro)



if __name__ == "__main__":
    main()
