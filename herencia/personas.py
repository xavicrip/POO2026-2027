# clase Persona

class Persona:
    def __init__(self, cedula, nombres, edad, sexo, contextura):
        self.cedula = cedula
        self.nombres = nombres
        self.edad = edad
        self.sexo = sexo
        self.contextura = contextura
        

    def __str__(self):
        return f"Hombre: {self.cedula}, {self.nombres}, {self.edad}, {self.sexo}, {self.contextura}"
    
    # metodos de la clase hombre
    def comer(self):
        print(f"{self.nombres} está comiendo")
    
    def dormir(self):
        print(f"{self.nombres} está durmiendo")
    
  
    