import pyttsx3

class Voice:
    def __init__(self, rate=170, volume=0.9):
        self.engine = pyttsx3.init()
        self.engine.setProperty("rate", rate)
        self.engine.setProperty("volume", volume)

    def falar(self, texto):
        self.engine.say(texto)
        self.engine.runAndWait()
