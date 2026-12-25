import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk
import cv2
import face_recognition
import json
import os
import csv
import time

# Archivo de base de datos
database_file = "../data/students_database.json"


class ModernBiometricApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Identificación Biométrica")
        self.root.geometry("1200x800")

        # Configurar estilo
        self.style = ttk.Style()
        self.style.configure("TLabel", font=("Helvetica", 10))
        self.style.configure("TButton", font=("Helvetica", 10), padding=5)

        # Variables de la aplicación
        self.database = load_database()
        self.known_names = []
        self.known_encodings = []
        self.load_students_data()
        self.cap = cv2.VideoCapture(0)
        self.camera_active = False
        self.registro = []
        self.estudiantes_detectados = set()

        # Crear el diseño principal
        self.create_main_layout()

        # Configurar eventos
        self.root.bind("<Escape>", lambda event: self.close_app())

    def create_main_layout(self):
        """Crea el diseño principal moderno de la aplicación"""
        # Frame principal
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Header con título
        header_frame = ttk.Frame(main_frame)
        header_frame.pack(fill=tk.X, pady=(0, 20))

        title_label = ttk.Label(header_frame,
                                text="Sistema de Identificación Biométrica",
                                font=("Helvetica", 24, "bold"))
        title_label.pack(side=tk.LEFT, padx=20)

        # Contenedor principal dividido en dos paneles
        content_frame = ttk.Frame(main_frame)
        content_frame.pack(fill=tk.BOTH, expand=True)

        # Panel izquierdo (cámara y datos del estudiante)
        left_panel = ttk.Frame(content_frame)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        # Frame de la cámara
        camera_frame = ttk.LabelFrame(left_panel, text="Cámara")
        camera_frame.pack(fill=tk.BOTH, expand=True)

        self.label_camara = ttk.Label(camera_frame)
        self.label_camara.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Botones de control de cámara
        btn_frame = ttk.Frame(camera_frame)
        btn_frame.pack(fill=tk.X, padx=10, pady=10)

        self.boton_camara = ttk.Button(btn_frame,
                                       text="Iniciar Cámara",
                                       command=self.toggle_camera)
        self.boton_camara.pack(side=tk.LEFT, padx=5)

        self.boton_desactivar = ttk.Button(btn_frame,
                                           text="Desactivar Cámara",
                                           command=self.desactivar_camara,
                                           state=tk.DISABLED)
        self.boton_desactivar.pack(side=tk.LEFT, padx=5)

        # Datos del estudiante
        info_frame = ttk.LabelFrame(left_panel, text="Información del Estudiante")
        info_frame.pack(fill=tk.X, pady=10)

        self.label_nombre = ttk.Label(info_frame, text="Nombre: ", font=("Helvetica", 12))
        self.label_nombre.pack(fill=tk.X, padx=10, pady=2)

        self.label_carrera = ttk.Label(info_frame, text="Carrera: ", font=("Helvetica", 12))
        self.label_carrera.pack(fill=tk.X, padx=10, pady=2)

        self.label_semestre = ttk.Label(info_frame, text="Semestre: ", font=("Helvetica", 12))
        self.label_semestre.pack(fill=tk.X, padx=10, pady=2)

        # Panel derecho (registro y controles)
        right_panel = ttk.Frame(content_frame)
        right_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Tabla de registro con scrollbar
        table_frame = ttk.LabelFrame(right_panel, text="Registro de Asistencia")
        table_frame.pack(fill=tk.BOTH, expand=True)

        # Scrollbar y tabla
        scroll_frame = ttk.Frame(table_frame)
        scroll_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        scrollbar = ttk.Scrollbar(scroll_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.tree = ttk.Treeview(scroll_frame,
                                 columns=("Hora", "Fecha", "Nombre", "ID", "Carrera", "Ciclo"),
                                 show="headings",
                                 yscrollcommand=scrollbar.set)

        # Configurar columnas
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)

        self.tree.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.tree.yview)

        # Botones de control
        control_frame = ttk.Frame(right_panel)
        control_frame.pack(fill=tk.X, pady=10)

        self.boton_agregar = ttk.Button(control_frame,
                                        text="Agregar Estudiante",
                                        command=self.agregar_estudiante)
        self.boton_agregar.pack(side=tk.LEFT, padx=5)

        export_button = ttk.Button(control_frame,
                                   text="Exportar Registro",
                                   command=self.guardar_csv)
        export_button.pack(side=tk.LEFT, padx=5)

    def load_students_data(self):
        """Carga los nombres y encodings de la base de datos."""
        self.known_names = []
        self.known_encodings = []
        for student_id, student_info in self.database.items():
            self.known_names.append(student_info["name"])
            self.known_encodings.append(student_info["embedding"])

    def toggle_camera(self):
        """Inicia o detiene la cámara."""
        if not self.camera_active:
            self.camera_active = True
            self.boton_camara.config(text="Detener Cámara", state=tk.DISABLED)
            self.boton_desactivar.config(state=tk.NORMAL)
            self.update_frame()
        else:
            self.camera_active = False
            self.boton_camara.config(text="Iniciar Cámara", state=tk.NORMAL)
            self.boton_desactivar.config(state=tk.DISABLED)

    def desactivar_camara(self):
        """Desactiva la cámara."""
        self.camera_active = False
        self.boton_camara.config(text="Iniciar Cámara", state=tk.NORMAL)
        self.boton_desactivar.config(state=tk.DISABLED)

    def update_frame(self):
        """Actualiza el frame de la cámara."""
        if self.camera_active:
            ret, frame = self.cap.read()
            if ret:
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                small_frame = cv2.resize(frame, (0, 0), fx=0.5, fy=0.5)
                rgb_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

                face_locations = face_recognition.face_locations(rgb_frame, model="hog")
                if face_locations:
                    face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)
                    for face_encoding, face_location in zip(face_encodings, face_locations):
                        matches = face_recognition.compare_faces(self.known_encodings, face_encoding)
                        if len(self.known_encodings) > 0:
                            face_distances = face_recognition.face_distance(self.known_encodings, face_encoding)
                            best_match_index = face_distances.argmin()

                            name = "Desconocido"
                            color = (0, 0, 255)
                            if matches[best_match_index]:
                                name = self.known_names[best_match_index]
                                color = (0, 255, 0)
                                self.mostrar_datos_estudiante(best_match_index)

                            top, right, bottom, left = [pos * 2 for pos in face_location]
                            cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
                            cv2.putText(frame, f"{name}", (left, top - 10),
                                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

                img = Image.fromarray(frame)
                img = img.resize((640, 480), Image.Resampling.LANCZOS)
                img_tk = ImageTk.PhotoImage(image=img)
                self.label_camara.config(image=img_tk)
                self.label_camara.image = img_tk

            self.root.after(10, self.update_frame)

    def mostrar_datos_estudiante(self, index):
        """Muestra los datos del estudiante detectado."""
        student_id = list(self.database.keys())[index]
        student_info = self.database[student_id]

        if student_id not in self.estudiantes_detectados:
            self.estudiantes_detectados.add(student_id)

            self.label_nombre.config(text=f"Nombre: {student_info['name']}")
            self.label_carrera.config(text=f"Carrera: {student_info['career']}")
            self.label_semestre.config(text=f"Semestre: {student_info['cycle']}")

            hora_actual = time.strftime("%H:%M:%S")
            fecha_actual = time.strftime("%Y-%m-%d")
            self.registro.append([
                hora_actual,
                fecha_actual,
                student_info["name"],
                student_id,
                student_info["career"],
                student_info["cycle"]
            ])

            self.actualizar_tabla()
            self.guardar_csv()

    def actualizar_tabla(self):
        """Actualiza la tabla de registro."""
        for item in self.tree.get_children():
            self.tree.delete(item)
        for registro in self.registro:
            self.tree.insert("", "end", values=registro)

    def guardar_csv(self):
        """Guarda los datos en un archivo CSV."""
        with open("registro_estudiantes.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Hora", "Fecha", "Nombre", "ID", "Carrera", "Ciclo"])
            writer.writerows(self.registro)

    def agregar_estudiante(self):
        """Abre una ventana para agregar un estudiante."""
        ventana_agregar = tk.Toplevel(self.root)
        ventana_agregar.title("Agregar Estudiante")
        ventana_agregar.geometry("400x300")

        frame = ttk.Frame(ventana_agregar)
        frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        ttk.Label(frame, text="Agregar Nuevo Estudiante",
                  font=("Helvetica", 16, "bold")).pack(pady=(0, 20))

        ttk.Button(frame, text="Tomar Foto",
                   command=lambda: self.capturar_imagen(ventana_agregar)).pack(pady=10, fill=tk.X)

        ttk.Button(frame, text="Seleccionar Imagen",
                   command=lambda: self.seleccionar_imagen(ventana_agregar)).pack(pady=10, fill=tk.X)

    def capturar_imagen(self, ventana):
        """Captura una imagen desde la cámara."""
        ret, frame = self.cap.read()
        if ret:
            embedding = extract_face_embedding(frame)
            if embedding is not None:
                cv2.imwrite("temp.jpg", frame)
                ventana.destroy()
                self.guardar_estudiante(embedding)

    def seleccionar_imagen(self, ventana):
        """Selecciona una imagen desde la computadora."""
        file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.jpg *.png")])
        if file_path:
            image = cv2.imread(file_path)
            embedding = extract_face_embedding(image)
            if embedding is not None:
                ventana.destroy()
                self.guardar_estudiante(embedding)

    def guardar_estudiante(self, embedding):
        """Guarda los datos del estudiante en la base de datos."""
        ventana_datos = tk.Toplevel(self.root)
        ventana_datos.title("Datos del Estudiante")
        ventana_datos.geometry("400x500")

        frame = ttk.Frame(ventana_datos)
        frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        ttk.Label(frame, text="Datos del Estudiante",
                  font=("Helvetica", 16, "bold")).pack(pady=(0, 20))

        # Campos de entrada
        campos = [("Nombre:", "nombre"), ("ID:", "id"),
                  ("Carrera:", "carrera"), ("Ciclo:", "ciclo")]
        entries = {}

        for label_text, key in campos:
            label_frame = ttk.Frame(frame)
            label_frame.pack(fill=tk.X, pady=5)
            ttk.Label(label_frame, text=label_text).pack(side=tk.LEFT)
            entry = ttk.Entry(label_frame)
            entry.pack(side=tk.RIGHT, fill=tk.X, expand=True)
            entries
            entries[key] = entry

        def guardar():
            datos = {key: entry.get() for key, entry in entries.items()}
            if all(datos.values()):
                self.database[datos['id']] = {
                    "name": datos['nombre'],
                    "career": datos['carrera'],
                    "cycle": datos['ciclo'],
                    "embedding": embedding.tolist()
                }
                save_database(self.database)
                self.load_students_data()
                ventana_datos.destroy()
                messagebox.showinfo("Éxito", "Estudiante agregado correctamente.")
            else:
                messagebox.showerror("Error", "Todos los campos son obligatorios.")

        ttk.Button(frame, text="Guardar", command=guardar).pack(pady=20, fill=tk.X)

    def close_app(self):
        """Cierra la aplicación y libera la cámara."""
        self.camera_active = False
        if self.cap.isOpened():
            self.cap.release()
        self.root.destroy()


def load_database():
    """Carga la base de datos de estudiantes desde un archivo JSON."""
    if os.path.exists(database_file):
        with open(database_file, "r") as file:
            try:
                content = file.read().strip()
                return json.loads(content) if content else {}
            except json.JSONDecodeError:
                print("Error en el archivo JSON. Creando uno nuevo.")
                return {}
    return {}


def save_database(database):
    """Guarda la base de datos de estudiantes en un archivo JSON."""
    with open(database_file, "w") as file:
        json.dump(database, file, indent=4)
    print("Base de datos actualizada.")


def extract_face_embedding(image):
    """Extrae el embedding facial de una imagen."""
    rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    face_encodings = face_recognition.face_encodings(rgb_image)
    if face_encodings:
        return face_encodings[0]
    else:
        messagebox.showerror("Error", "No se detectó ningún rostro. Intenta nuevamente.")
        return None


if __name__ == "__main__":
    root = tk.Tk()
    app = ModernBiometricApp(root)
    root.protocol("WM_DELETE_WINDOW", app.close_app)
    root.mainloop()