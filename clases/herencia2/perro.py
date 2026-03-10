from clases.herencia1.animal import Animal

class Perro(Animal):
    def __init__(self,nombre,especie,fuerzaMordida):
        super().__init__(nombre, especie)
        self.fuerzaMordida = fuerzaMordida
    def ladrar(self):
        print("El perro esta ladrando")