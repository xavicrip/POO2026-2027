# clase mujer

class Mujer:
    def __init__(self, cedula, nombres, edad, sexo, contextura, ciclo_ovulatorio):
        self.cedula = cedula
        self.nombres = nombres
        self.edad = edad
        self.sexo = sexo
        self.contextura = contextura
        self.ciclo_ovulatorio = ciclo_ovulatorio

    def __str__(self):
        return f"Mujer: {self.cedula}, {self.nombres}, {self.edad}, {self.sexo}, {self.contextura}, {self.ciclo_ovulatorio}"
    
    # metodos de la clase mujer
    def comer(self):
        print(f"{self.nombres} está comiendo")
    
    def dormir(self):
        print(f"{self.nombres} está durmiendo")
    
    def concebir(self):
        print(f"{self.nombres} está dando aluz")
    
    