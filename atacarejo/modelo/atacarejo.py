from modelo.excecoes import (ProdutoDuplicadoError, ProdutoNaoEncontradoError,
                             VendaVaziaError)
from modelo.produto import ProdutoAtacado, ProdutoVarejo
from modelo.venda import Venda


class Atacarejo:
    def __init__(self, nome_loja):
        self.nome_loja = nome_loja
        self.__produtos = {}  # codigo -> Produto
        self.vendas = []

    def cadastrar_produto(self, produto):
        # TODO: ProdutoDuplicadoError se o código já existir
        pass

    def buscar_produto(self, codigo):
        # TODO: ProdutoNaoEncontradoError se não existir
        pass

    def remover_produto(self, codigo):
        pass

    def listar_produtos(self):
        pass

    def buscar_por_nome(self, texto):
        # TODO: comparar usando lower()
        pass

    def nova_venda(self):
        pass

    def qtd_vendas(self):
        # TODO: contar as linhas de vendas.txt (sem arquivo: 0)
        pass

    def registrar_venda(self, venda):
        # TODO: VendaVaziaError se não tiver itens; guardar e gravar no arquivo
        pass

    def total_vendido(self):
        # TODO: somar o 4º campo de vendas.txt (sem arquivo: 0)
        pass

    def salvar_produtos(self):
        # TODO: produtos.txt, modo "w", encoding="utf-8"
        pass

    def carregar_produtos(self):
        # TODO: sem arquivo, começa vazio
        # TODO: pular linhas estragadas ou repetidas (usar set) e contar quantas
        pass

    def salvar_venda(self, venda):
        # TODO: vendas.txt, modo "a", encoding="utf-8"
        pass
