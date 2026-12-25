from PyQt6 import QtCore, QtGui, QtWidgets
from PyQt6.QtWidgets import QTextEdit
import json
import cv2
import face_recognition
import subprocess

database_file = 'data/students_database.json'
data = {}


class Ui_Dialog(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.resize(471, 801)
        self.widget = QtWidgets.QWidget(parent=Dialog)
        self.widget.setGeometry(QtCore.QRect(0, 0, 471, 801))
        self.widget.setObjectName("widget")
        self.fondo_aguila = QtWidgets.QLabel(parent=self.widget)
        self.fondo_aguila.setGeometry(QtCore.QRect(0, 0, 471, 801))
        self.fondo_aguila.setStyleSheet("border-image: url(data/images/login.jpg);\n"
"")
        self.fondo_aguila.setText("")
        self.fondo_aguila.setObjectName("fondo_aguila")
        self.boton_foto = QtWidgets.QPushButton(parent=self.widget)
        self.boton_foto.setGeometry(QtCore.QRect(70, 480, 141, 41))
        font = QtGui.QFont()
        font.setFamily("Times New Roman")
        font.setPointSize(10)
        self.boton_foto.setFont(font)
        self.boton_foto.setStyleSheet("QPushButton#boton_foto {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:0, y2:1, \n"
"        stop:0 rgba(126, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"    color: rgba(255, 255, 255, 210);\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton#boton_foto:hover {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:0, y2:1, \n"
"        stop:0 rgba(150, 20, 20, 255), stop:1 rgba(0, 0, 0, 255));\n"
"}\n"
"\n"
"QPushButton#boton_foto:pressed {\n"
"    padding-left: 5px;\n"
"    padding-top: 5px;\n"
"    background-color: rgba(50, 0, 0, 200);\n"
"}\n"
"")
        self.boton_foto.setObjectName("boton_foto")
        self.boton_seleccionar = QtWidgets.QPushButton(parent=self.widget)
        self.boton_seleccionar.setGeometry(QtCore.QRect(230, 480, 141, 41))
        font = QtGui.QFont()
        font.setFamily("Times New Roman")
        font.setPointSize(10)
        self.boton_seleccionar.setFont(font)
        self.boton_seleccionar.setStyleSheet("QPushButton#boton_seleccionar {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:0, y2:1, \n"
"        stop:0 rgba(126, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"    color: rgba(255, 255, 255, 210);\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton#botonseleccionar:hover_2 {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:0, y2:1, \n"
"        stop:0 rgba(150, 20, 20, 255), stop:1 rgba(0, 0, 0, 255));\n"
"}\n"
"\n"
"QPushButton#boton_seleccionar:pressed {\n"
"    padding-left: 5px;\n"
"    padding-top: 5px;\n"
"    background-color: rgba(50, 0, 0, 200);\n"
"}\n"
"")
        self.boton_seleccionar.setObjectName("boton_seleccionar")
        self.Id_2 = QtWidgets.QLineEdit(parent=self.widget)
        self.Id_2.setGeometry(QtCore.QRect(60, 270, 301, 61))
        self.Id_2.setStyleSheet("background-color: rgba(0, 0, 0, 0);\n"
"border: none;\n"
"border-bottom: 2px solid rgba(105, 118, 132, 255);\n"
"color: rgba(255, 255, 255, 230);\n"
"padding-bottom: 7px;\n"
"")
        self.Id_2.setText("")
        self.Id_2.setObjectName("Id_2")
        self.carrera_2 = QtWidgets.QLineEdit(parent=self.widget)
        self.carrera_2.setGeometry(QtCore.QRect(60, 340, 301, 61))
        self.carrera_2.setStyleSheet("background-color: rgba(0, 0, 0, 0);\n"
"border: none;\n"
"border-bottom: 2px solid rgba(105, 118, 132, 255);\n"
"color: rgba(255, 255, 255, 230);\n"
"padding-bottom: 7px;\n"
"")
        self.carrera_2.setText("")
        self.carrera_2.setObjectName("carrera_2")
        self.ciclo = QtWidgets.QLineEdit(parent=self.widget)
        self.ciclo.setGeometry(QtCore.QRect(60, 410, 301, 61))
        self.ciclo.setStyleSheet("background-color: rgba(0, 0, 0, 0);\n"
"border: none;\n"
"border-bottom: 2px solid rgba(105, 118, 132, 255);\n"
"color: rgba(255, 255, 255, 230);\n"
"padding-bottom: 7px;\n"
"")
        self.ciclo.setText("")
        self.ciclo.setObjectName("ciclo")
        self.Titulo = QtWidgets.QLabel(parent=Dialog)
        self.Titulo.setGeometry(QtCore.QRect(150, 150, 141, 51))
        font = QtGui.QFont()
        font.setFamily("Times New Roman")
        font.setPointSize(23)
        font.setBold(True)
        font.setWeight(75)
        self.Titulo.setFont(font)
        self.Titulo.setStyleSheet("color: rgba(255,255,255,210);")
        self.Titulo.setObjectName("Titulo")
        self.nombre_est_2 = QtWidgets.QLineEdit(parent=Dialog)
        self.nombre_est_2.setGeometry(QtCore.QRect(60, 200, 301, 61))
        self.nombre_est_2.setStyleSheet("background-color: rgba(0, 0, 0, 0);\n"
"border: none;\n"
"border-bottom: 2px solid rgba(105, 118, 132, 255);\n"
"color: rgba(255, 255, 255, 230);\n"
"padding-bottom: 7px;\n"
"")
        self.nombre_est_2.setText("")
        self.nombre_est_2.setObjectName("nombre_est_2")

        self.retranslateUi(Dialog)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

        self.boton_foto.clicked.connect(self.goToCam)

        self.boton_seleccionar.clicked.connect(self.select_image)

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "Dialog"))
        self.boton_foto.setText(_translate("Dialog", "Tomar foto"))
        self.boton_seleccionar.setText(_translate("Dialog", "Seleccionar foto"))
        self.Id_2.setPlaceholderText(_translate("Dialog", "ID:"))
        self.carrera_2.setPlaceholderText(_translate("Dialog", "Carrera:"))
        self.ciclo.setPlaceholderText(_translate("Dialog", "Ciclo:"))
        self.Titulo.setText(_translate("Dialog", "Registro"))
        self.nombre_est_2.setPlaceholderText(_translate("Dialog", "Nombre del estudiante:"))

    def saveToDatabase(self):
        tempfile = 'data/tempData.json'

        with open(tempfile, 'r') as file:
            embeddingData = json.load(file)

        name = self.nombre_est_2.text()
        student_id = self.Id_2.text()
        career = self.carrera_2.text()
        cycle = self.ciclo.text()

        # Cargar la base de datos existente
        try:
            with open(database_file, 'r') as file:
                data = json.load(file)
        except FileNotFoundError:
            data = {}

        # Actualizar la base de datos con los nuevos datos
        data[student_id] = {
            'name': name,
            'career': career,
            'cycle': cycle,
            'embedding': embeddingData
        }

        # Guardar la base de datos actualizada
        with open(database_file, 'w') as file:
            json.dump(data, file, indent=4)

        print(f'Estudiante {name} agregado exitosamente.')

        self.nombre_est_2.clear()
        self.Id_2.clear()
        self.carrera_2.clear()
        self.ciclo.clear()

        QtWidgets.QApplication.quit()

    def goToCam(self):
        python_executable = r'venv\Scripts\python.exe'
        script_path = r'data\ui\foto2.py'
        subprocess.run([python_executable, script_path])
        self.saveToDatabase()

    def select_image(self):
        file_name, _ = QtWidgets.QFileDialog.getOpenFileName(None, "Seleccionar Imagen", "",
                                                             "Images (*.png *.xpm *.jpg *.jpeg);;All Files (*)")
        if file_name:
            file_name = cv2.imread(file_name)
            # Obtener embedding facial
            embedding = extract_face_embedding(file_name)
            if embedding is None:
                return

            # Ingresar información del estudiante
            name = self.nombre_est_2.text()
            student_id = self.Id_2.text()
            career = self.carrera_2.text()
            cycle = self.ciclo.text()

            try:
                with open(database_file, 'r') as file:
                    data = json.load(file)
            except FileNotFoundError:
                data = {}

            # Guardar en la base de datos
            data[student_id] = {
                "name": name,
                "career": career,
                "cycle": cycle,
                "embedding": embedding.tolist()
            }

            with open(database_file, 'w') as file:
                json.dump(data, file, indent=4)

            print(f"Estudiante {name} agregado exitosamente.")

            self.nombre_est_2.clear()
            self.Id_2.clear()
            self.carrera_2.clear()
            self.ciclo.clear()

            QtWidgets.QApplication.quit()

def extract_face_embedding(image):
    """Extrae el embedding facial de una imagen."""
    rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    face_encodings = face_recognition.face_encodings(rgb_image)

    if face_encodings:
        return face_encodings[0]
    else:
        print("No se detectó ningún rostro. Intenta nuevamente.")
        return None

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Dialog = QtWidgets.QDialog()
    ui = Ui_Dialog()
    ui.setupUi(Dialog)
    Dialog.show()
    sys.exit(app.exec())
