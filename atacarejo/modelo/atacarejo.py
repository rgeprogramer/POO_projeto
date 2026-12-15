from modelo.excecoes import (ProdutoDuplicadoError, ProdutoNaoEncontradoError,
                             VendaVaziaError)
from modelo.produto import ProdutoAtacado, ProdutoVarejo
from modelo.venda import Venda


class Atacarejo:
    ARQ_PRODUTOS = "produtos.txt"
    ARQ_VENDAS = "vendas.txt"

    def __init__(self, nome_loja="Atacarejo Bom Preço"):
        self.nome_loja = nome_loja
        self.__produtos = {}
        self.vendas = []
        self.linhas_ignoradas = 0
        self.carregar_produtos()

    # ---------- produtos ----------
    def cadastrar_produto(self, produto):
        codigo = produto.get_codigo()
        if codigo in self.__produtos:
            raise ProdutoDuplicadoError(codigo)
        self.__produtos[codigo] = produto
        self.salvar_produtos()

    def buscar_produto(self, codigo):
        if codigo not in self.__produtos:
            raise ProdutoNaoEncontradoError(codigo)
        return self.__produtos[codigo]

    def remover_produto(self, codigo):
        self.buscar_produto(codigo)  # lança se não existir
        del self.__produtos[codigo]
        self.salvar_produtos()

    def listar_produtos(self):
        return list(self.__produtos.values())

    def buscar_por_nome(self, texto):
        texto = texto.strip().lower()
        return [p for p in self.__produtos.values()
                if texto in p.get_nome().lower()]

    # ---------- vendas ----------
    def nova_venda(self):
        return Venda(self.qtd_vendas() + 1)

    def registrar_venda(self, venda):
        if len(venda.itens) == 0:
            raise VendaVaziaError()
        self.salvar_venda(venda)
        self.vendas.append(venda)

    def qtd_vendas(self):
        try:
            with open(self.ARQ_VENDAS, "r", encoding="utf-8") as arq:
                return sum(1 for linha in arq if linha.strip())
        except FileNotFoundError:
            return 0

    def total_vendido(self):
        total = 0.0
        try:
            with open(self.ARQ_VENDAS, "r", encoding="utf-8") as arq:
                for linha in arq:
                    linha = linha.strip()
                    if not linha:
                        continue
                    campos = linha.split(";")
                    try:
                        total += float(campos[3])
                    except (IndexError, ValueError):
                        pass  # linha estragada não entra na soma
        except FileNotFoundError:
            return 0.0
        return total

    # ---------- arquivos ----------
    def salvar_produtos(self):
        with open(self.ARQ_PRODUTOS, "w", encoding="utf-8") as arq:
            for produto in self.__produtos.values():
                arq.write(produto.para_linha() + "\n")

    def carregar_produtos(self):
        #Carrega produtos.txt. Devolve quantas linhas foram ignoradas.
        self.__produtos = {}
        self.linhas_ignoradas = 0
        codigos_lidos = set()
        try:
            with open(self.ARQ_PRODUTOS, "r", encoding="utf-8") as arq:
                for linha in arq:
                    linha = linha.strip()
                    if not linha:
                        continue
                    campos = linha.split(";")
                    try:
                        codigo, nome, preco, tipo = campos[:4]
                        if codigo in codigos_lidos:
                            raise ValueError("código repetido")
                        if tipo == "varejo":
                            produto = ProdutoVarejo(codigo, nome, float(preco))
                        elif tipo == "atacado":
                            produto = ProdutoAtacado(
                                codigo, nome, float(preco), float(campos[4]))
                        else:
                            raise ValueError("tipo desconhecido")
                    except Exception:  # linha estragada: pula e continua
                        self.linhas_ignoradas += 1
                        continue
                    codigos_lidos.add(codigo)
                    self.__produtos[codigo] = produto
        except FileNotFoundError:
            pass  # primeira execução: começa vazio
        return self.linhas_ignoradas

    def salvar_venda(self, venda):
        with open(self.ARQ_VENDAS, "a", encoding="utf-8") as arq:
            arq.write(venda.para_linha() + "\n")