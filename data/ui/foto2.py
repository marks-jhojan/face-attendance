from PyQt6 import QtCore, QtGui, QtWidgets
import cv2
from PyQt6.QtGui import QImage, QPixmap
import json
import face_recognition

from backup.interfaz_2do import extract_face_embedding


class Ui_Dialog(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName("Capturar foto database")
        Dialog.resize(741, 541)
        Dialog.setMaximumSize(741, 541)
        Dialog.setMinimumSize(741, 541)
        self.widget = QtWidgets.QWidget(parent=Dialog)
        self.widget.setGeometry(QtCore.QRect(0, 0, 751, 541))
        self.widget.setObjectName("widget")
        self.label = QtWidgets.QLabel(parent=self.widget)
        self.label.setGeometry(QtCore.QRect(0, 0, 751, 541))
        self.label.setStyleSheet("border-image: url(data/images/fondo_cam.jpg);")
        self.label.setText("")
        self.label.setObjectName("label")
        self.label_2 = QtWidgets.QLabel(parent=self.widget)
        self.label_2.setGeometry(QtCore.QRect(120, 90, 491, 281))
        self.label_2.setText("")
        self.label_2.setObjectName("label_2")
        self.foto2 = QtWidgets.QPushButton(parent=self.widget)
        self.foto2.setGeometry(QtCore.QRect(330, 420, 90, 90))
        self.foto2.setStyleSheet("QPushButton#foto2 {\n"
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
"QPushButton#foto2:hover {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:0, y2:1, \n"
"        stop:0 rgba(150, 20, 20, 255), stop:1 rgba(0, 0, 0, 255));\n"
"}\n"
"\n"
"QPushButton#foto2:pressed {\n"
"    background-color: rgba(50, 0, 0, 200);\n"
"}\n"
"")
        self.foto2.setText("")
        self.foto2.setObjectName("foto2")

        self.retranslateUi(Dialog)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

        QtCore.QMetaObject.connectSlotsByName(Dialog)

        self.cap = cv2.VideoCapture(0)
        self.timer = QtCore.QTimer()
        self.timer.timeout.connect(self.update_frame)
        self.timer.start(30)
        self.captured_frame = None

        self.foto2.clicked.connect(self.capture_frame)

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "Dialog"))

    def update_frame(self):
        ret, frame = self.cap.read()
        if ret:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            image = QImage(frame, frame.shape[1], frame.shape[0], frame.strides[0], QImage.Format.Format_RGB888)
            self.label_2.setPixmap(QPixmap.fromImage(image))

    def capture_frame(self):
        ret, frame = self.cap.read()
        if ret:
            self.captured_frame = frame

        embedding = extract_face_embedding(self.captured_frame).tolist()

        database_file = "data/tempData.json"

        with open(database_file, "w") as file:
            json.dump(embedding, file, indent=4)

        QtWidgets.QApplication.quit()

    def extract_face_embedding(image):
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
