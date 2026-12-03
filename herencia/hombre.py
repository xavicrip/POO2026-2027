# clase Hombre que hereda de Persona

from personas import Persona

class Hombre(Persona):
    def __init__(self, cedula, nombres, edad, sexo, contextura, estado_prostatico):
        super().__init__(cedula, nombres, edad, sexo, contextura)
        self.estado_prostatico = estado_prostatico

    def __str__(self):
        return f"Hombre: {self.cedula}, {self.nombres}, {self.edad}, {self.sexo}, {self.contextura}, {self.estado_prostatico}"
    
    # metodos de la clase Hombre
    def registrar_PSA(self):
        print(f"{self.nombres} está registrando su PSA")
    
    