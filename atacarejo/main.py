import math
import sys
from pathlib import Path

from PySide6.QtCore import QFile, Qt
from PySide6.QtGui import QPixmap
from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import QApplication, QMessageBox  

from modelo.atacarejo import Atacarejo
from modelo.excecoes import AtacarejoError
from modelo.produto import ProdutoAtacado, ProdutoVarejo
from modelo.venda import Venda



def formatar(valor):
    return f"R$ {valor:.2f}".replace(".", ",")



def ler_numero(texto):
    numero = float(texto.strip().replace(",", "."))
    
    if not math.isfinite(numero):
        raise ValueError("número inválido")
    return numero


def aviso(mensagem):
    QMessageBox.warning(janela, "Atenção", mensagem)



def preencher_lista_produtos(produtos):
    janela.lst_produtos.clear()
    for produto in produtos:
        
        texto = str(produto)
        if produto.tipo() == "atacado":
            texto += " - atacado"
        else:
            texto += " - varejo"
        janela.lst_produtos.addItem(texto)
        janela.lst_produtos.item(janela.lst_produtos.count() - 1).setData(
            Qt.UserRole, produto.get_codigo())



def preencher_combo_produtos():
    janela.cmb_produto.clear()
    for produto in atacarejo.listar_produtos():
        
        janela.cmb_produto.addItem(str(produto), produto.get_codigo())



def preencher_lista_itens():
    janela.lst_itens.clear()
    for item in venda_atual.itens:
        texto = str(item)
        produto = item.produto
        if produto.tipo() == "atacado" and item.quantidade >= ProdutoAtacado.QTD_ATACADO:
            texto += " (preço de atacado)"
        janela.lst_itens.addItem(texto)


def atualizar_tela():
    
    janela.lbl_qtd_produtos.setText(str(len(atacarejo.listar_produtos())))
    janela.lbl_qtd_vendas.setText(str(atacarejo.qtd_vendas()))
    total_vendido = formatar(atacarejo.total_vendido())
    janela.lbl_total_vendido_inicio.setText(total_vendido)
    janela.lbl_total_vendido.setText(f"Total vendido: {total_vendido}")

    
    buscar_produtos(janela.txt_busca.text())

    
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

       
        if janela.rad_atacado.isChecked():
            preco_atacado = ler_numero(janela.txt_preco_atacado.text())
            produto = ProdutoAtacado(codigo, nome, preco, preco_atacado)
        else:
            produto = ProdutoVarejo(codigo, nome, preco)

        atacarejo.cadastrar_produto(produto)  
    except AtacarejoError as erro:
        aviso(str(erro))
        return
    except ValueError:
        aviso("Preencha o código, o nome e os preços (use apenas números).")
        return

    
    janela.txt_codigo.clear()
    janela.txt_nome.clear()
    janela.txt_preco.clear()
    janela.txt_preco_atacado.clear()
    janela.txt_busca.clear()  
    atualizar_tela()


def buscar_produtos(texto):
   
    preencher_lista_produtos(atacarejo.buscar_por_nome(texto))


def remover_produto():
    item = janela.lst_produtos.currentItem()
    if item is None:
        aviso("Selecione um produto na lista para remover.")
        return

    codigo = item.data(Qt.UserRole)
    try:
        atacarejo.remover_produto(codigo)  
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
    posicao = janela.lst_itens.currentRow()  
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



def reiniciar_venda():
    global venda_atual
    venda_atual = atacarejo.nova_venda()
    janela.cmb_pagamento.setCurrentIndex(0)  
    janela.spn_quantidade.setValue(1)
    preencher_lista_itens()
    atualizar_total()


def finalizar_venda():
    try:
        atacarejo.registrar_venda(venda_atual) 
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


janela.rad_varejo.setChecked(True)
janela.txt_preco_atacado.setEnabled(False)  # só o atacado usa esse campo
janela.rad_atacado.toggled.connect(janela.txt_preco_atacado.setEnabled)
janela.btn_cadastrar.clicked.connect(cadastrar_produto)
janela.txt_busca.textChanged.connect(buscar_produtos)
janela.btn_remover.clicked.connect(remover_produto)


janela.spn_quantidade.setMinimum(1)
janela.btn_adicionar_item.clicked.connect(adicionar_item)
janela.btn_remover_item.clicked.connect(remover_item)
janela.cmb_pagamento.currentIndexChanged.connect(atualizar_total)
janela.btn_finalizar.clicked.connect(finalizar_venda)
janela.btn_cancelar.clicked.connect(cancelar_venda)

atualizar_tela()
janela.show()


if atacarejo.linhas_ignoradas > 0:
    aviso(f"{atacarejo.linhas_ignoradas} linha(s) do produtos.txt estavam "
          "estragadas ou repetidas e foram ignoradas.")

sys.exit(app.exec())