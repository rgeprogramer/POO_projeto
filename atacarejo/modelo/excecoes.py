
class AtacarejoError(Exception):
    pass



class ValorInvalidoError(AtacarejoError):
    def __init__(self, valor, mensagem):
        
        super().__init__(mensagem)
        
        self.valor = valor



class QuantidadeInvalidaError(AtacarejoError):
    def __init__(self, quantidade):
        super().__init__(f"Quantidade inválida: {quantidade}")
        
        self.quantidade = quantidade



class ProdutoDuplicadoError(AtacarejoError):
    def __init__(self, codigo):
        super().__init__(f"Já existe um produto com o código {codigo}")
        
        self.codigo = codigo



class ProdutoNaoEncontradoError(AtacarejoError):
    def __init__(self, codigo):
        super().__init__(f"Produto não encontrado: {codigo}")
        
        self.codigo = codigo



class VendaVaziaError(AtacarejoError):
    def __init__(self):
        super().__init__("A venda não tem itens")
