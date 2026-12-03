# clase Mujer que hereda de Persona

from personas import Persona

class Mujer(Persona):
    def __init__(self, cedula, nombres, edad, sexo, contextura, ciclo_ovulatorio):
        super().__init__(cedula, nombres, edad, sexo, contextura)
        self.ciclo_ovulatorio = ciclo_ovulatorio

    def __str__(self):
        return f"Mujer: {self.cedula}, {self.nombres}, {self.edad}, {self.sexo}, {self.contextura}, {self.ciclo_ovulatorio}"
    
    # metodos de la clase Mujer
    def concebir(self):
        print(f"{self.nombres} está concebiendo")
