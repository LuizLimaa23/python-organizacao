# This Python file uses the following encoding: utf-8
import sys
from database import inserir
from database import criartabela
from database import listar
from PyQt6.QtWidgets import QApplication, QWidget, QInputDialog
from database import buscarmaterias

# Important:
# You need to run the following command to generate the ui_form.py file
#     pyside6-uic form.ui -o ui_form.py, or
#     pyside2-uic form.ui -o ui_form.py
from ui_form import Ui_Widget

class Widget(QWidget):
    def __init__(self, parent=None):
        criartabela('materias')

        super().__init__(parent)
        self.ui = Ui_Widget()
        self.ui.setupUi(self)
        self.ui.btnAdicionar.clicked.connect(self.adicionar_materia)
        self.ui.listaMaterias.itemClicked.connect(self.mostrar_materia)
    def adicionar_materia(self):
            nome, ok = QInputDialog.getText(self, 'Nova Matéria', 'Nome da matéria:')
            if ok:
                meta, ok = QInputDialog.getText(self, 'Meta', 'Meta de horas:')
                if ok:
                    print("inserindo:", nome, meta)
                    inserir('materias',nome, meta)
                    self.ui.listaMaterias.addItem(nome)
    def mostrar_materia(self, item):
        resultados = listar('materias')
        results = buscarmaterias(item.text())
        self.ui.labelNome.setText(f"Nome: {results[1]}")
        self.ui.labelMeta.setText(f"Meta: {results[2]}")
        self.ui.labelConcluidas.setText(f"Concluidas: {results[3]}")



if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = Widget()
    widget.show()
    sys.exit(app.exec())
