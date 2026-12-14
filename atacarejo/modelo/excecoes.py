# Exceção base do sistema: todas as outras herdam dela
class AtacarejoError(Exception):
    pass


# Preço inválido ou forma de pagamento inválida
class ValorInvalidoError(AtacarejoError):
    def __init__(self, valor, mensagem):
        # Envia a mensagem para a classe mãe
        super().__init__(mensagem)
        # Guarda o valor que causou o erro
        self.valor = valor


# Quantidade menor que 1 ou fracionada
class QuantidadeInvalidaError(AtacarejoError):
    def __init__(self, quantidade):
        super().__init__(f"Quantidade inválida: {quantidade}")
        # Guarda a quantidade que causou o erro
        self.quantidade = quantidade


# Código de produto já cadastrado
class ProdutoDuplicadoError(AtacarejoError):
    def __init__(self, codigo):
        super().__init__(f"Já existe um produto com o código {codigo}")
        # Guarda o código repetido
        self.codigo = codigo


# Código de produto que não existe
class ProdutoNaoEncontradoError(AtacarejoError):
    def __init__(self, codigo):
        super().__init__(f"Produto não encontrado: {codigo}")
        # Guarda o código procurado
        self.codigo = codigo


# Tentativa de finalizar uma venda sem itens
class VendaVaziaError(AtacarejoError):
    def __init__(self):
        super().__init__("A venda não tem itens")
