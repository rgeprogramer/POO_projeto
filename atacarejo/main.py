import math
import sys
from pathlib import Path

from PySide6.QtCore import QFile, Qt
from PySide6.QtGui import QPixmap
from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import QApplication, QMessageBox  # QMessageBox: avisos de erro

from modelo.atacarejo import Atacarejo
from modelo.excecoes import AtacarejoError
from modelo.produto import ProdutoAtacado, ProdutoVarejo
from modelo.venda import Venda


# Transforma 21.25 em "R$ 21,25"
def formatar(valor):
    return f"R$ {valor:.2f}".replace(".", ",")


# Lê um número digitado: aceita vírgula e lança ValueError se não for número
def ler_numero(texto):
    numero = float(texto.strip().replace(",", "."))
    # float("nan") e float("inf") são aceitos pelo Python, mas não servem como preço
    if not math.isfinite(numero):
        raise ValueError("número inválido")
    return numero


def aviso(mensagem):
    QMessageBox.warning(janela, "Atenção", mensagem)


# Preenche a lista de produtos (a lista completa ou o resultado da busca)
def preencher_lista_produtos(produtos):
    janela.lst_produtos.clear()
    for produto in produtos:
        # Mostra o produto e guarda o código dentro do item da lista
        texto = str(produto)
        if produto.tipo() == "atacado":
            texto += " - atacado"
        else:
            texto += " - varejo"
        janela.lst_produtos.addItem(texto)
        janela.lst_produtos.item(janela.lst_produtos.count() - 1).setData(
            Qt.UserRole, produto.get_codigo())


# Recarrega o combo de produtos da página Vendas
def preencher_combo_produtos():
    janela.cmb_produto.clear()
    for produto in atacarejo.listar_produtos():
        # O segundo argumento (userData) guarda o código para achar o produto depois
        janela.cmb_produto.addItem(str(produto), produto.get_codigo())


# Mostra os itens da venda atual
def preencher_lista_itens():
    janela.lst_itens.clear()
    for item in venda_atual.itens:
        texto = str(item)
        produto = item.produto
        if produto.tipo() == "atacado" and item.quantidade >= ProdutoAtacado.QTD_ATACADO:
            texto += " (preço de atacado)"
        janela.lst_itens.addItem(texto)


def atualizar_tela():
    # Cards da página Início
    janela.lbl_qtd_produtos.setText(str(len(atacarejo.listar_produtos())))
    janela.lbl_qtd_vendas.setText(str(atacarejo.qtd_vendas()))
    total_vendido = formatar(atacarejo.total_vendido())
    janela.lbl_total_vendido_inicio.setText(total_vendido)
    janela.lbl_total_vendido.setText(f"Total vendido: {total_vendido}")

    # Lista de produtos (respeitando o que está digitado na busca)
    buscar_produtos(janela.txt_busca.text())

    # Página Vendas
    preencher_combo_produtos()
    preencher_lista_itens()
    atualizar_total()


def cadastrar_produto():
    codigo = janela.txt_codigo.text().strip()
    nome = janela.txt_nome.text().strip()

    try:
        if codigo == "" or nome == "":
            raise ValueError("código e nome são obrigatórios")

        preco = ler_numero(janela.txt_preco.text())

        # Cria a classe filha certa conforme o botão escolhido
        if janela.rad_atacado.isChecked():
            preco_atacado = ler_numero(janela.txt_preco_atacado.text())
            produto = ProdutoAtacado(codigo, nome, preco, preco_atacado)
        else:
            produto = ProdutoVarejo(codigo, nome, preco)

        atacarejo.cadastrar_produto(produto)  # também grava o produtos.txt
    except AtacarejoError as erro:
        aviso(str(erro))
        return
    except ValueError:
        aviso("Preencha o código, o nome e os preços (use apenas números).")
        return

    # Deu certo: limpa os campos e atualiza a tela
    janela.txt_codigo.clear()
    janela.txt_nome.clear()
    janela.txt_preco.clear()
    janela.txt_preco_atacado.clear()
    janela.txt_busca.clear()  # a busca (se tiver texto) atualiza a lista sozinha
    atualizar_tela()


def buscar_produtos(texto):
    # Texto vazio devolve todos os produtos, pois "" está em qualquer nome
    preencher_lista_produtos(atacarejo.buscar_por_nome(texto))


def remover_produto():
    item = janela.lst_produtos.currentItem()
    if item is None:
        aviso("Selecione um produto na lista para remover.")
        return

    codigo = item.data(Qt.UserRole)
    try:
        atacarejo.remover_produto(codigo)  # também regrava o produtos.txt
    except AtacarejoError as erro:
        aviso(str(erro))
        return
    atualizar_tela()


def adicionar_item():
    codigo = janela.cmb_produto.currentData()
    if codigo is None:
        aviso("Cadastre um produto antes de montar uma venda.")
        return

    try:
        produto = atacarejo.buscar_produto(codigo)
        venda_atual.adicionar_item(produto, janela.spn_quantidade.value())
    except AtacarejoError as erro:
        aviso(str(erro))
        return

    janela.spn_quantidade.setValue(1)
    preencher_lista_itens()
    atualizar_total()


def remover_item():
    posicao = janela.lst_itens.currentRow()  # -1 quando nada está selecionado
    if posicao == -1:
        aviso("Selecione um item da venda para remover.")
        return

    venda_atual.remover_item(posicao)
    preencher_lista_itens()
    atualizar_total()


def atualizar_total():
    try:
        venda_atual.definir_pagamento(janela.cmb_pagamento.currentText())
    except AtacarejoError as erro:
        aviso(str(erro))
        return

    texto = f"Total: {formatar(venda_atual.total())}"
    if venda_atual.forma_pagamento == "Pix":
        texto += " (Pix -5%)"
    janela.lbl_total.setText(texto)


# Começa uma venda nova e limpa a parte da venda na tela
def reiniciar_venda():
    global venda_atual
    venda_atual = atacarejo.nova_venda()
    janela.cmb_pagamento.setCurrentIndex(0)  # volta para a primeira forma
    janela.spn_quantidade.setValue(1)
    preencher_lista_itens()
    atualizar_total()


def finalizar_venda():
    try:
        atacarejo.registrar_venda(venda_atual)  # lança erro se não tiver itens; grava o vendas.txt
    except AtacarejoError as erro:
        aviso(str(erro))
        return

    QMessageBox.information(
        janela, "Venda registrada",
        f"Venda {venda_atual.numero} registrada: {formatar(venda_atual.total())}")
    reiniciar_venda()
    atualizar_tela()


def cancelar_venda():
    reiniciar_venda()


pasta = Path(__file__).parent
caminho_ui = pasta / "telas" / "janela_atacarejo.ui"
ui_file = QFile(str(caminho_ui))

if not ui_file.open(QFile.ReadOnly):
    raise RuntimeError(f"Não foi possível abrir {caminho_ui}: {ui_file.errorString()}")

app = QApplication(sys.argv)
janela = QUiLoader().load(ui_file)
ui_file.close()

# O construtor do Atacarejo já carrega o produtos.txt
atacarejo = Atacarejo("Atacarejo Bom Preço")
venda_atual = atacarejo.nova_venda()

janela.lbl_logo.setPixmap(QPixmap(str(pasta / "imagens" / "logo.png")))
janela.lbl_nome_loja.setText(atacarejo.nome_loja)
janela.lbl_boas_vindas.setText(atacarejo.nome_loja)
janela.cmb_pagamento.addItems(Venda.FORMAS_PAGAMENTO)

# Menu e atalhos
janela.btn_menu_inicio.clicked.connect(lambda: janela.stk_paginas.setCurrentIndex(0))
janela.btn_menu_produtos.clicked.connect(lambda: janela.stk_paginas.setCurrentIndex(1))
janela.btn_menu_vendas.clicked.connect(lambda: janela.stk_paginas.setCurrentIndex(2))
janela.btn_atalho_produtos.clicked.connect(lambda: janela.stk_paginas.setCurrentIndex(1))
janela.btn_atalho_vendas.clicked.connect(lambda: janela.stk_paginas.setCurrentIndex(2))

# Produtos
janela.rad_varejo.setChecked(True)
janela.txt_preco_atacado.setEnabled(False)  # só o atacado usa esse campo
janela.rad_atacado.toggled.connect(janela.txt_preco_atacado.setEnabled)
janela.btn_cadastrar.clicked.connect(cadastrar_produto)
janela.txt_busca.textChanged.connect(buscar_produtos)
janela.btn_remover.clicked.connect(remover_produto)

# Vendas
janela.spn_quantidade.setMinimum(1)
janela.btn_adicionar_item.clicked.connect(adicionar_item)
janela.btn_remover_item.clicked.connect(remover_item)
janela.cmb_pagamento.currentIndexChanged.connect(atualizar_total)
janela.btn_finalizar.clicked.connect(finalizar_venda)
janela.btn_cancelar.clicked.connect(cancelar_venda)

atualizar_tela()
janela.show()

# Avisa quantas linhas do produtos.txt foram ignoradas ao carregar
if atacarejo.linhas_ignoradas > 0:
    aviso(f"{atacarejo.linhas_ignoradas} linha(s) do produtos.txt estavam "
          "estragadas ou repetidas e foram ignoradas.")

sys.exit(app.exec())