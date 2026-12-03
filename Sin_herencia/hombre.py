# clase hombre

class Hombre:
    def __init__(self, cedula, nombres, edad, sexo, contextura, estado_prostatico):
        self.cedula = cedula
        self.nombres = nombres
        self.edad = edad
        self.sexo = sexo
        self.contextura = contextura
        self.estado_prostatico = estado_prostatico

    def __str__(self):
        return f"Hombre: {self.cedula}, {self.nombres}, {self.edad}, {self.sexo}, {self.contextura}, {self.estado_prostatico}"
    
    # metodos de la clase hombre
    def comer(self):
        print(f"{self.nombres} está comiendo")
    
    def dormir(self):
        print(f"{self.nombres} está durmiendo")
    
    def registrar_PSA(self):
        print(f"{self.nombres} está registrando su PSA")
    
    