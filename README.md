# Registro de asistencia con reconocimiento facial

Aplicación de escritorio en Python con PyQt6, OpenCV y `face_recognition`.

- `interfaz.py`: ventana principal con cámara y registro.
- `data/ui/`: ventanas para registrar personas y ver los registros.
- `backup/`: versiones anteriores y generador de la base.

**Uso:** copia `data/students_database.example.json` como `data/students_database.json` y ejecuta `python interfaz.py` desde la raíz. Faltan los fondos de las ventanas. En esta copia solo se comprobó la sintaxis.

**Privacidad:** no se incluyen fotos, vectores faciales ni registros de personas, y `.gitignore` los bloquea. Pide consentimiento antes de registrar a alguien.

## English summary

Desktop attendance app using PyQt6, OpenCV and `face_recognition`. No photos, face embeddings or logs are included. Only the syntax was checked for this copy. Get consent before enrolling anyone.
