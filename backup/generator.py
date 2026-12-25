import cv2
import face_recognition
import json
import os

database_file = "../data/students_database.json"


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


def capture_image():
    """Captura una imagen desde la cámara."""
    camera = cv2.VideoCapture(0)
    print("Presiona 's' para tomar la foto.")
    while True:
        ret, frame = camera.read()
        cv2.imshow("Captura de Imagen", frame)

        # Presionar 's' para tomar la foto y salir
        if cv2.waitKey(1) & 0xFF == ord('s'):
            break

    camera.release()
    cv2.destroyAllWindows()
    return frame


def choose_image_from_computer():
    """Selecciona una imagen desde la computadora."""
    path = input("Ingresa la ruta de la imagen: ")
    image_path = (r'3ro\ ').replace(" ", "")+path+'.jpg'
    if os.path.exists(image_path):
        return cv2.imread(image_path)
    else:
        print("Ruta inválida. Intenta de nuevo.")
        return None


def extract_face_embedding(image):
    """Extrae el embedding facial de una imagen."""
    rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    face_encodings = face_recognition.face_encodings(rgb_image)

    if face_encodings:
        return face_encodings[0]
    else:
        print("No se detectó ningún rostro. Intenta nuevamente.")
        return None


def add_student(database):
    """Agrega un estudiante a la base de datos."""
    print("=== Opciones para agregar estudiante ===")
    print("1. Tomarse una foto")
    print("2. Seleccionar imagen de la computadora")
    choice = input("Elige una opción (1/2): ")

    # Capturar imagen según la opción seleccionada
    if choice == "1":
        image = capture_image()
    elif choice == "2":
        image = choose_image_from_computer()
    else:
        print("Opción inválida.")
        return

    if image is None:
        return

    # Obtener embedding facial
    embedding = extract_face_embedding(image)
    if embedding is None:
        return

    # Ingresar información del estudiante
    name = input("Nombre del estudiante: ")
    student_id = input("ID del estudiante: ")
    career = input("Carrera: ")
    cycle = input("Ciclo: ")

    # Guardar en la base de datos
    database[student_id] = {
        "name": name,
        "career": career,
        "cycle": cycle,
        "embedding": embedding.tolist()
    }

    save_database(database)
    print(f"Estudiante {name} agregado exitosamente.")


database = load_database()
add_student(database)