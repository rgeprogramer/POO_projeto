from modelo.atacarejo import Atacarejo
from modelo.excecoes import (ProdutoDuplicadoError, ProdutoNaoEncontradoError,
                             QuantidadeInvalidaError, ValorInvalidoError,
                             VendaVaziaError)
from modelo.produto import ProdutoAtacado, ProdutoVarejo
from modelo.venda import Venda


def main():
    # TODO: criar produtos de varejo e atacado e conferir os cálculos

    try:
        ProdutoVarejo("P99", "Teste", -1)
    except ValorInvalidoError as erro:
        print(erro)

    # TODO: QuantidadeInvalidaError
    # TODO: ProdutoDuplicadoError
    # TODO: ProdutoNaoEncontradoError
    # TODO: VendaVaziaError


if __name__ == "__main__":
    main()
