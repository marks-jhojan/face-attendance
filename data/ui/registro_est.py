import csv
from PyQt6 import QtCore, QtGui, QtWidgets

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName("Dataframe")
        Dialog.resize(941, 611)
        Dialog.setMaximumSize(941, 611)
        Dialog.setMinimumSize(941, 611)
        self.widget = QtWidgets.QWidget(parent=Dialog)
        self.widget.setGeometry(QtCore.QRect(0, 0, 941, 611))
        self.widget.setStyleSheet("")
        self.widget.setObjectName("widget")
        self.label = QtWidgets.QLabel(parent=self.widget)
        self.label.setGeometry(QtCore.QRect(0, 0, 941, 611))
        self.label.setStyleSheet("border-image: url(data/images/fondo_data.jpg);")
        self.label.setText("")
        self.label.setObjectName("label")
        self.registroo = QtWidgets.QTableWidget(parent=self.widget)
        self.registroo.setGeometry(QtCore.QRect(100, 90, 771, 491))
        self.registroo.setObjectName("registroo")
        self.registroo.setColumnCount(5)
        self.registroo.setHorizontalHeaderLabels(["Fecha y Hora", "Nombre", "ID", "Carrera", "Ciclo"])

        # Ajustar el ancho de las columnas
        self.registroo.setColumnWidth(0, 150)  # Fecha y Hora
        self.registroo.setColumnWidth(1, 150)  # Nombre
        self.registroo.setColumnWidth(2, 100)  # ID
        self.registroo.setColumnWidth(3, 200)  # Carrera
        self.registroo.setColumnWidth(4, 150)  # Ciclo

        self.titulo = QtWidgets.QLabel(parent=self.widget)
        self.titulo.setGeometry(QtCore.QRect(340, 20, 311, 71))
        font = QtGui.QFont()
        font.setFamily("Times New Roman")
        font.setPointSize(19)
        font.setBold(True)
        self.titulo.setFont(font)
        self.titulo.setStyleSheet("color: rgba(255,255,255,210);")
        self.titulo.setObjectName("titulo")

        self.retranslateUi(Dialog)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

        self.load_data()

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "Dialog"))
        self.titulo.setText(_translate("Dialog", "Registro de estudiantes"))

    def load_data(self):
        with open('data/recognition_log.csv', mode='r') as file:
            reader = csv.reader(file)
            for row_index, row_data in enumerate(reader):
                self.registroo.insertRow(row_index)
                for column_index, data in enumerate(row_data):
                    self.registroo.setItem(row_index, column_index, QtWidgets.QTableWidgetItem(data))

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Dialog = QtWidgets.QDialog()
    ui = Ui_Dialog()
    ui.setupUi(Dialog)
    Dialog.show()
    sys.exit(app.exec())