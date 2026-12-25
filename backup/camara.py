import face_recognition
import cv2
import json
import numpy as np

embedding_file = "../data/students_database.json"

def load_database():
    try:
        with open(embedding_file, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"File {embedding_file} not found.")
        exit()

students_data = load_database()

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

def open_camera():
    video_capture = cv2.VideoCapture(0)

    if not video_capture.isOpened():
        print("Could not access the camera.")
        exit()

    return video_capture

def take_photo(video_capture):
    ret, frame = video_capture.read()
    if not ret:
        print("Error capturing frame.")
        return None
    return frame

def main():
    video_capture = open_camera()
    print("Starting camera... Press 's' to take a photo and 'q' to exit.")

    while True:
        frame = take_photo(video_capture)
        if frame is None:
            break

        cv2.imshow("Facial Recognition", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord('s'):
            frame = reconocimiento_facial(frame)
            cv2.imshow("Facial Recognition", frame)
            cv2.waitKey(0)  # Wait for the window to close
        elif key == ord('q'):
            break

    video_capture.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()