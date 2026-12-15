import sys

from PySide6.QtCore import QFile
from PySide6.QtGui import QPixmap
from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import QApplication, QMessageBox  # QMessageBox: avisos de erro

from modelo.atacarejo import Atacarejo
from modelo.excecoes import AtacarejoError
from modelo.produto import ProdutoAtacado, ProdutoVarejo
from modelo.venda import Venda

from pathlib import Path


def atualizar_tela():
    # TODO: cards, lista, combo, itens e totais (valores como R$ 21,25)
    pass


def cadastrar_produto():
    # TODO: tratar AtacarejoError e ValueError; aceitar vírgula no preço
    pass


def buscar_produtos(texto):
    pass


def remover_produto():
    pass


def adicionar_item():
    pass


def remover_item():
    pass


def atualizar_total():
    pass


def finalizar_venda():
    pass


def cancelar_venda():
    pass

caminho_ui = Path(__file__).parent / "telas/janela_atacarejo.ui"
ui_file = QFile(str(caminho_ui))

if not ui_file.open(QFile.ReadOnly):
    raise RuntimeError(f"Não foi possível abrir {caminho_ui}: {ui_file.errorString()}")

app = QApplication(sys.argv)
janela = QUiLoader().load(ui_file)

atacarejo = Atacarejo("Atacarejo Bom Preço")
atacarejo.carregar_produtos()  # TODO: avisar quantas linhas foram ignoradas
venda_atual = atacarejo.nova_venda()

janela.lbl_logo.setPixmap(QPixmap("imagens/logo.png"))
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
janela.rad_atacado.toggled.connect(janela.txt_preco_atacado.setEnabled)
janela.btn_cadastrar.clicked.connect(cadastrar_produto)
janela.txt_busca.textChanged.connect(buscar_produtos)
janela.btn_remover.clicked.connect(remover_produto)

# Vendas
janela.btn_adicionar_item.clicked.connect(adicionar_item)
janela.btn_remover_item.clicked.connect(remover_item)
janela.cmb_pagamento.currentIndexChanged.connect(atualizar_total)
janela.btn_finalizar.clicked.connect(finalizar_venda)
janela.btn_cancelar.clicked.connect(cancelar_venda)

atualizar_tela()
janela.show()
sys.exit(app.exec())
