from clases.herencia1.animal import Animal

class Gato(Animal):
    def __init__(self,nombre,especie,velocidad):
        super().__init__(nombre, especie)
        self.velocidad = velocidad
    def maullar(self):
        print("El gato esta maullando")