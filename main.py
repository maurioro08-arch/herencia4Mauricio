from clases.herencia2.pez import Pez
from clases.herencia2.perro import Perro
from clases.herencia2.gato import Gato

def main():
    pez = Pez("Nemo","Pez payaso",4)
    print(pez)
    pez.respirar()
    pez.nadar()
    
    perro = Perro("Zeus","Pitbull blue",400)
    print(perro)
    perro.respirar()
    perro.ladrar()
    
    gato = Gato("Garfield","naranja",28)
    print(gato)
    gato.respirar()
    gato.maullar()
    
if __name__ == '__main__':
    main()