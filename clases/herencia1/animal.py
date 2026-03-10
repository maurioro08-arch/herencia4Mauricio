class Animal(object):
    
    def __init__(self,nombre,especie):
        self.nombre = nombre
        self.especie = especie
        
    def __str__(self):
        return self.nombre+" "+self.especie
    
    def respirar(self):
        print("El animal esta respidando...")