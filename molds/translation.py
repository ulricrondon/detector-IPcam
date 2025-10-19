class Translator:
    def __init__(self):
        self.nomes = {
            "person": "pessoa",
            "chair": "cadeira",
            "cell phone": "celular",
            "tv": "televisão",
            "dog": "cachorro",
            "cat": "gato",
            "car": "carro",
            "bicycle": "bicicleta",
            "bus": "ônibus",
            "bottle": "garrafa",
            "book": "livro",
            "cup": "copo",
            "laptop": "notebook",
            "keyboard": "teclado",
            "mouse": "mouse",
        }

    def traduzir(self, nome_en):
        return self.nomes.get(nome_en, nome_en)
