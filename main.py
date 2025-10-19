from molds.camera import Camera
from molds.translation import Translator
from molds.voice import Voice
from molds.detector import Detector
import cv2

def main():

    url_camera = "http://192.168.0.2:8080/video"  
    camera = Camera(intervalo=10, url=url_camera)
    translator = Translator()
    voice = Voice()
    detector = Detector("molds/yolov8n.pt", translator)

    print("Iniciando detecção (modo de capturas). Pressione 'q' para sair.")

    while True:
        frame = camera.capturar_frame()
        if frame is not None:
            frame, objetos = detector.detectar(frame)

            for obj in objetos:
                print(f"Detectado: {obj}")
                voice.falar(f"{obj} detectado")

            cv2.imshow("Detecção de Objetos", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    camera.liberar()

if __name__ == "__main__":
    main()
