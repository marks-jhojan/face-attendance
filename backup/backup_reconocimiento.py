from PyQt6 import QtCore, QtGui, QtWidgets
import cv2
from PyQt6.QtGui import QImage, QPixmap
import numpy as np
import face_recognition
import json


embedding_file = "../data/students_database.json"

def load_database():
    try:
        with open(embedding_file, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"File {embedding_file} not found.")
        exit()

students_data = load_database()

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.resize(1642, 901)
        self.widget = QtWidgets.QWidget(parent=Dialog)
        self.widget.setGeometry(QtCore.QRect(70, 30, 1201, 741))
        self.widget.setObjectName("widget")
        self.Fondo_gris = QtWidgets.QLabel(parent=self.widget)
        self.Fondo_gris.setGeometry(QtCore.QRect(10, 0, 1171, 681))
        self.Fondo_gris.setStyleSheet("border-image: url(interfaz.jpg);\n"
"border-top-left-radius: 50px;\n"
"border-bottom-right-radius: 50px;\n"
"border-top-right-radius: 50px;\n"
"border-bottom-left-radius: 50px;\n"
"\n"
"\n"
"\n"
"\n"
"")
        self.Fondo_gris.setText("")
        self.Fondo_gris.setObjectName("Fondo_gris")
        self.UnidadAcademica = QtWidgets.QTextBrowser(parent=self.widget)
        self.UnidadAcademica.setEnabled(True)
        self.UnidadAcademica.setGeometry(QtCore.QRect(860, 160, 301, 131))
        font = QtGui.QFont()
        font.setFamily("Monotype Corsiva")
        font.setPointSize(12)
        font.setBold(True)
        font.setItalic(True)
        font.setWeight(75)
        self.UnidadAcademica.setFont(font)
        self.UnidadAcademica.setStyleSheet("background: transparent;\n"
"border: none;")
        self.UnidadAcademica.setObjectName("UnidadAcademica")
        self.Boton_registro = QtWidgets.QPushButton(parent=self.widget)
        self.Boton_registro.setGeometry(QtCore.QRect(840, 540, 151, 51))
        font = QtGui.QFont()
        font.setFamily("Monotype Corsiva")
        font.setPointSize(12)
        font.setBold(True)
        font.setItalic(True)
        font.setWeight(75)
        self.Boton_registro.setFont(font)
        self.Boton_registro.setStyleSheet("QPushButton#Boton_registro {\n"
"    background-color: rgba(126, 0, 0, 219); /* Rojo oscuro de inicio */\n"
"    color: rgba(255, 255, 255, 210);\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton#Boton_registro:hover {\n"
"    background-color: rgba(180, 60, 60, 219); /* Rojo más suave al pasar el cursor */\n"
"}\n"
"\n"
"QPushButton#Boton_registro:pressed {\n"
"    padding-left: 5px;\n"
"    padding-top: 5px;\n"
"    background-color: rgba(200, 80, 80, 255); /* Rojo aún más claro al hacer clic */\n"
"}\n"
"")
        self.Boton_registro.setObjectName("Boton_registro")
        self.Boton_agg = QtWidgets.QPushButton(parent=self.widget)
        self.Boton_agg.setGeometry(QtCore.QRect(1010, 540, 151, 51))
        font = QtGui.QFont()
        font.setFamily("Monotype Corsiva")
        font.setPointSize(11)
        font.setBold(True)
        font.setItalic(True)
        font.setWeight(75)
        self.Boton_agg.setFont(font)
        self.Boton_agg.setStyleSheet("QPushButton#Boton_agg {\n"
"    background-color: rgba(126, 0, 0, 219); /* Rojo oscuro de inicio */\n"
"    color: rgba(255, 255, 255, 210);\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton#Boton_agg:hover {\n"
"    background-color: rgba(180, 60, 60, 219); /* Rojo más suave al pasar el cursor */\n"
"}\n"
"\n"
"QPushButton#Boton_agg:pressed {\n"
"    padding-left: 5px;\n"
"    padding-top: 5px;\n"
"    background-color: rgba(200, 80, 80, 255); /* Rojo aún más claro al hacer clic */\n"
"}\n"
"")
        self.Boton_agg.setObjectName("Boton_agg")
        self.label_camera = QtWidgets.QLabel(parent=self.widget)
        self.label_camera.setGeometry(QtCore.QRect(160, 140, 571, 311))
        self.label_camera.setText("")
        self.label_camera.setObjectName("label_camera")
        self.texto_foto = QtWidgets.QTextBrowser(parent=self.widget)
        self.texto_foto.setEnabled(True)
        self.texto_foto.setGeometry(QtCore.QRect(380, 610, 121, 41))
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
        self.foto.setGeometry(QtCore.QRect(400, 520, 90, 90))
        self.foto.setStyleSheet("QPushButton#foto {\n"
"    background-color: rgba(126, 0, 0, 219); /* Rojo oscuro de inicio */\n"
"    color: rgba(255, 255, 255, 210);\n"
"    border-radius: 45px;\n"
"    min-width: 90px;\n"
"    min-height: 90px;\n"
"    max-width: 90px;\n"
"    max-height: 90px;\n"
"}\n"
"\n"
"QPushButton#foto:hover {\n"
"    background-color: rgba(180, 60, 60, 219); /* Rojo más suave al pasar el cursor */\n"
"}\n"
"\n"
"QPushButton#foto:pressed {\n"
"    background-color: rgba(200, 80, 80, 255); /* Rojo aún más claro al hacer clic */\n"
"}\n"
"")
        self.foto.setText("")
        self.foto.setObjectName("foto")
        self.volver = QtWidgets.QPushButton(parent=self.widget)
        self.volver.setGeometry(QtCore.QRect(110, 540, 151, 51))
        font = QtGui.QFont()
        font.setFamily("Monotype Corsiva")
        font.setPointSize(11)
        font.setBold(True)
        font.setWeight(75)
        self.volver.setFont(font)
        self.volver.setStyleSheet("QPushButton#volver {\n"
"    background-color: rgba(126, 0, 0, 219); /* Rojo oscuro de inicio */\n"
"    color: rgba(255, 255, 255, 210);\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton#volver:hover {\n"
"    background-color: rgba(180, 60, 60, 219); /* Rojo más suave al pasar el cursor */\n"
"}\n"
"\n"
"QPushButton#volver:pressed {\n"
"    padding-left: 5px;\n"
"    padding-top: 5px;\n"
"    background-color: rgba(200, 80, 80, 255); /* Rojo aún más claro al hacer clic */\n"
"}\n"
"")
        self.volver.setObjectName("volver")

        self.retranslateUi(Dialog)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

        # Initialize camera
        self.cap = cv2.VideoCapture(0)
        self.timer = QtCore.QTimer()
        self.timer.timeout.connect(self.update_frame)
        self.timer.start(20)

        # Connect buttons to methods
        self.foto.clicked.connect(self.capture_and_freeze_frame)
        self.volver.clicked.connect(self.resume_camera)

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "Dialog"))
        self.UnidadAcademica.setHtml(_translate("Dialog", "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"</style></head><body style=\" font-family:\'Monotype Corsiva\'; font-size:12pt; font-weight:600; font-style:italic;\">\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:14pt; font-weight:400; font-style:normal; color:#ffffff;\">Unidad Académica de Informática, Ciencias de la Computación, e Innovación Tecnológica</span></p></body></html>"))
        self.Boton_registro.setText(_translate("Dialog", "Ver Registro"))
        self.Boton_agg.setText(_translate("Dialog", "Agregar Estudiante"))
        self.texto_foto.setHtml(_translate("Dialog", "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"</style></head><body style=\" font-family:\'Monotype Corsiva\'; font-size:12pt; font-weight:600; font-style:italic;\">\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:14pt; font-weight:400; color:#ffffff;\">Foto</span></p></body></html>"))
        self.volver.setText(_translate("Dialog", "Reanudar Camara"))

    def update_frame(self):
        if not hasattr(self, 'freeze_frame') or not self.freeze_frame:
            ret, frame = self.cap.read()
            if ret:
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                image = QImage(frame, frame.shape[1], frame.shape[0], frame.strides[0], QImage.Format.Format_RGB888)
                self.label_camera.setPixmap(QPixmap.fromImage(image))

    def capture_and_freeze_frame(self):
        ret, frame = self.cap.read()
        if ret:
            self.freeze_frame = True
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            frame = reconocimiento_facial(frame)
            image = QImage(frame, frame.shape[1], frame.shape[0], frame.strides[0], QImage.Format.Format_RGB888)
            self.label_camera.setPixmap(QPixmap.fromImage(image))
            return image



    def resume_camera(self):
        self.freeze_frame = False

def compare_image_with_database(image_embedding):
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
        return best_match["name"], best_match["career"], best_match["cycle"]
    else:
        return " ", " ", " "

def reconocimiento_facial(frame):
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    face_locations = face_recognition.face_locations(rgb_frame, model="hog")
    if face_locations:
        face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)
        for face_encoding, face_location in zip(face_encodings, face_locations):
            name, career, cycle = compare_image_with_database(face_encoding)

            color = (0, 0, 255) if name == " " else (0, 255, 0)

            # Adjust positions by scale
            top, right, bottom, left = face_location
            cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
            cv2.putText(frame, f"{name}", (left, top - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
    return frame

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Dialog = QtWidgets.QDialog()
    ui = Ui_Dialog()
    ui.setupUi(Dialog)
    Dialog.show()
    sys.exit(app.exec())
