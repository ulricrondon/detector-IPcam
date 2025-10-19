from ultralytics import YOLO
import cv2
import time

class Detector:
    def __init__(self, modelo_path, translator):
        self.modelo = YOLO(modelo_path)
        self.translator = translator
        self.ultimas_vistas = {}
        self.tempo_limite = 3.0

    def detectar(self, frame):
        agora = time.time()
        resultados = self.modelo(frame, verbose=False)
        objetos_no_frame = set()

        for r in resultados:
            for box in r.boxes:
                cls_id = int(box.cls[0])
                nome_en = self.modelo.names[cls_id]
                nome_objeto = self.translator.traduzir(nome_en)

                x1, y1, x2, y2 = map(int, box.xyxy[0])
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.putText(frame, nome_objeto, (x1, y1 - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

                objetos_no_frame.add(nome_objeto)

        a_anunciar = []
        for obj in objetos_no_frame:
            prev = self.ultimas_vistas.get(obj)
            if (prev is None) or ((agora - prev) > self.tempo_limite):
                a_anunciar.append(obj)
            self.ultimas_vistas[obj] = agora

        for obj in list(self.ultimas_vistas.keys()):
            if (agora - self.ultimas_vistas[obj]) > self.tempo_limite and obj not in objetos_no_frame:
                del self.ultimas_vistas[obj]

        return frame, a_anunciar
