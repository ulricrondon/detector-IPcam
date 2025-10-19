import cv2
import time

class Camera:
    def __init__(self, intervalo=10, url=None):
        # se não passar url, usa webcam local
        self.camera = cv2.VideoCapture(url if url else 0)
        self.intervalo = intervalo
        self.ultimo_tempo = 0

    def capturar_frame(self):
        agora = time.time()
        if agora - self.ultimo_tempo >= self.intervalo:
            self.ultimo_tempo = agora
            ret, frame = self.camera.read()
            if ret:
                return frame
        return None

    def liberar(self):
        self.camera.release()
        cv2.destroyAllWindows()
