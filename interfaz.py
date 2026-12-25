from PyQt6 import QtCore, QtGui, QtWidgets
import cv2
from PyQt6.QtGui import QImage, QPixmap
import numpy as np
import face_recognition
import json
import subprocess
import csv
from datetime import datetime

embedding_file = "data/students_database.json"

def load_database():
    try:
        with open(embedding_file, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"File {embedding_file} not found.")
        exit()

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.resize(1171, 681)
        Dialog.setMinimumSize(1171, 681)
        Dialog.setMaximumSize(1171, 681)
        self.widget = QtWidgets.QWidget(parent=Dialog)
        self.widget.setGeometry(QtCore.QRect(0, 0, 1170, 681))
        self.widget.setObjectName("widget")
        self.Fondo_gris = QtWidgets.QLabel(parent=self.widget)
        self.Fondo_gris.setGeometry(QtCore.QRect(0, 0, 1171, 681))
        self.Fondo_gris.setStyleSheet("border-image: url(data/images/interfaz.jpg);")
        self.Fondo_gris.setText("")
        self.Fondo_gris.setObjectName("Fondo_gris")
        self.UnidadAcademica = QtWidgets.QTextBrowser(parent=self.widget)
        self.UnidadAcademica.setEnabled(True)
        self.UnidadAcademica.setGeometry(QtCore.QRect(830, 170, 301, 131))
        font = QtGui.QFont()
        font.setFamily("Times New Roman")
        font.setPointSize(12)
        font.setBold(False)
        font.setItalic(False)
        font.setWeight(50)
        self.UnidadAcademica.setFont(font)
        self.UnidadAcademica.setStyleSheet("background: transparent;\n"
"border: none;")
        self.UnidadAcademica.setObjectName("UnidadAcademica")
        self.Boton_registro = QtWidgets.QPushButton(parent=self.widget)
        self.Boton_registro.setGeometry(QtCore.QRect(820, 570, 151, 51))
        font = QtGui.QFont()
        font.setFamily("Times New Roman")
        font.setPointSize(12)
        font.setBold(False)
        font.setItalic(False)
        font.setWeight(50)
        self.Boton_registro.setFont(font)
        self.Boton_registro.setStyleSheet("QPushButton#Boton_registro {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:0, y2:1, \n"
"        stop:0 rgba(126, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"    color: rgba(255, 255, 255, 210);\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton#Boton_registro:hover {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:0, y2:1, \n"
"        stop:0 rgba(150, 20, 20, 255), stop:1 rgba(0, 0, 0, 255));\n"
"}\n"
"\n"
"QPushButton#Boton_registro:pressed {\n"
"    padding-left: 5px;\n"
"    padding-top: 5px;\n"
"    background-color: rgba(50, 0, 0, 200);\n"
"}\n"
"")
        self.Boton_registro.setObjectName("Boton_registro")
        self.Boton_agg = QtWidgets.QPushButton(parent=self.widget)
        self.Boton_agg.setGeometry(QtCore.QRect(990, 570, 151, 51))
        font = QtGui.QFont()
        font.setFamily("Times New Roman")
        font.setPointSize(11)
        font.setBold(False)
        font.setItalic(False)
        font.setWeight(50)
        self.Boton_agg.setFont(font)
        self.Boton_agg.setStyleSheet("QPushButton#Boton_agg {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:0, y2:1, \n"
"        stop:0 rgba(126, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"    color: rgba(255, 255, 255, 210);\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton#Boton_agg:hover {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:0, y2:1, \n"
"        stop:0 rgba(150, 20, 20, 255), stop:1 rgba(0, 0, 0, 255));\n"
"}\n"
"\n"
"QPushButton#Boton_agg:pressed {\n"
"    padding-left: 5px;\n"
"    padding-top: 5px;\n"
"    background-color: rgba(50, 0, 0, 200);\n"
"}\n"
"")
        self.Boton_agg.setObjectName("Boton_agg")
        self.label_camera = QtWidgets.QLabel(parent=self.widget)
        self.label_camera.setGeometry(QtCore.QRect(160, 130, 571, 321))
        self.label_camera.setText("")
        self.label_camera.setObjectName("label_camera")
        self.texto_foto = QtWidgets.QTextBrowser(parent=self.widget)
        self.texto_foto.setEnabled(True)
        self.texto_foto.setGeometry(QtCore.QRect(370, 630, 121, 41))
        font = QtGui.QFont()
        font.setFamily("Monotype Corsiva")
        font.setPointSize(12)
        font.setBold(True)
        font.setItalic(True)
        font.setWeight(75)
        self.texto_foto.setFont(font)
        self.texto_foto.setStyleSheet("background: transparent;\n"
"border: none;")
        self.texto_foto.setObjectName("texto_foto")
        self.foto = QtWidgets.QPushButton(parent=self.widget)
        self.foto.setGeometry(QtCore.QRect(390, 540, 90, 90))
        self.foto.setStyleSheet("QPushButton#foto {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:0, y2:1, \n"
"        stop:0 rgba(126, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"    color: rgba(255, 255, 255, 210);\n"
"    border-radius: 45px;\n"
"    min-width: 90px;\n"
"    min-height: 90px;\n"
"    max-width: 90px;\n"
"    max-height: 90px;\n"
"}\n"
"\n"
"QPushButton#foto:hover {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:0, y2:1, \n"
"        stop:0 rgba(150, 20, 20, 255), stop:1 rgba(0, 0, 0, 255));\n"
"}\n"
"\n"
"QPushButton#foto:pressed {\n"
"    background-color: rgba(50, 0, 0, 200);\n"
"}\n"
"")
        self.foto.setText("")
        self.foto.setObjectName("foto")
        self.info = QtWidgets.QLabel(parent=self.widget)
        self.info.setGeometry(QtCore.QRect(840, 300, 291, 251))
        self.info.setText("")
        self.info.setObjectName("info")
        self.label_2 = QtWidgets.QLabel(parent=self.widget)
        self.label_2.setGeometry(QtCore.QRect(850, 30, 261, 161))
        self.label_2.setStyleSheet("border-image: url(data/images/ucacue.png);")
        self.label_2.setText("")
        self.label_2.setObjectName("label_2")

        self.retranslateUi(Dialog)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

        # Initialize camera
        self.cap = cv2.VideoCapture(0)
        self.timer = QtCore.QTimer()
        self.timer.timeout.connect(self.update_frame)
        self.timer.start(20)

        # Connect buttons to methods
        self.foto.clicked.connect(self.capture_and_freeze_frame)

        self.Boton_agg.clicked.connect(self.goToRegister)

        self.Boton_registro.clicked.connect(self.goToDataframe)

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "Interfaz"))
        self.UnidadAcademica.setHtml(_translate("Dialog", "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"</style></head><body style=\" font-family:\'Times New Roman\'; font-size:12pt; font-weight:400; font-style:normal;\">\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:14pt; color:#ffffff;\">Unidad Académica de Informática, Ciencias de la Computación, e Innovación Tecnológica</span></p></body></html>"))
        self.Boton_registro.setText(_translate("Dialog", "Ver Registro"))
        self.Boton_agg.setText(_translate("Dialog", "Agregar Estudiante"))
        self.texto_foto.setHtml(_translate("Dialog", "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"</style></head><body style=\" font-family:\'Monotype Corsiva\'; font-size:12pt; font-weight:600; font-style:italic;\">\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:\'Times New Roman\'; font-size:14pt; font-weight:400; font-style:normal; color:#ffffff;\">Foto</span></p></body></html>"))

    def update_frame(self):
        if not hasattr(self, 'freeze_frame') or not self.freeze_frame:
            ret, frame = self.cap.read()
            if ret:
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                image = QImage(frame, frame.shape[1], frame.shape[0], frame.strides[0], QImage.Format.Format_RGB888)
                self.label_camera.setPixmap(QPixmap.fromImage(image))

    def capture_and_freeze_frame(self):
        # Reload the database
        self.students_data = load_database()

        ret, frame = self.cap.read()
        if ret:
            self.freeze_frame = True
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            frame = reconocimiento_facial(frame, self.students_data)
            image = QImage(frame, frame.shape[1], frame.shape[0], frame.strides[0], QImage.Format.Format_RGB888)
            self.label_camera.setPixmap(QPixmap.fromImage(image))
            QtCore.QTimer.singleShot(3000, self.resume_camera)
            return image

    def resume_camera(self):
        self.freeze_frame = False

    def goToRegister(self):
        self.cap.release()  # Detener la cámara
        python_executable = r'venv\Scripts\python.exe'
        script_path = r'data\ui\registro_1.py'
        subprocess.run([python_executable, script_path])
        self.cap = cv2.VideoCapture(0)  # Reanudar la cámara

    def goToDataframe(self):
        self.cap.release()  # Detener la cámara
        python_executable = r'venv\Scripts\python.exe'
        script_path = r'data\ui\registro_est.py'
        subprocess.run([python_executable, script_path])
        self.cap = cv2.VideoCapture(0)  # Reanudar la cámara


def reconocimiento_facial(frame, students_data):
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    face_locations = face_recognition.face_locations(rgb_frame, model="hog")
    if face_locations:
        face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)
        for face_encoding, face_location in zip(face_encodings, face_locations):
            name, career, cycle = compare_image_with_database(face_encoding, students_data)
            color = (0, 0, 255) if name == " " else (0, 255, 0)
            top, right, bottom, left = face_location
            cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
            cv2.putText(frame, f"{name}", (left, top - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
    return frame

# Agrega esta función para guardar los datos en un archivo CSV
def save_recognition_data(name, student_id, career, cycle):
    with open('data/recognition_log.csv', mode='a', newline='') as file:
        writer = csv.writer(file)
        now = datetime.now()
        date_time = now.strftime("%Y-%m-%d %H:%M:%S")
        writer.writerow([date_time, name, student_id, career, cycle])

# Modifica la función `compare_image_with_database` para llamar a `save_recognition_data`
def compare_image_with_database(image_embedding, students_data):
    max_similarity = -1
    best_match = None

    for student_id, student_info in students_data.items():
        db_embedding = np.array(student_info["embedding"]).reshape(1, -1)
        image_embedding = np.array(image_embedding).reshape(1, -1)
        similarity = face_recognition.face_distance(db_embedding, image_embedding)[0]

        if similarity < max_similarity or max_similarity == -1:
            max_similarity = similarity
            best_match = student_info

    if max_similarity < 0.6:  # Similarity threshold
        save_recognition_data(best_match["name"], student_id, best_match["career"], best_match["cycle"])
        return best_match["name"], best_match["career"], best_match["cycle"]
    else:
        return " ", " ", " "

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Dialog = QtWidgets.QDialog()
    ui = Ui_Dialog()
    ui.setupUi(Dialog)
    Dialog.show()
    sys.exit(app.exec())