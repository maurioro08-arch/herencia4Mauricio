from clases.herencia1.animal import Animal

class Pez(Animal):
    def __init__(self,nombre,especie,aletas):
        super().__init__(nombre, especie)
        self.aletas = aletas
    def nadar(self):
        print("El pez esta nadando")