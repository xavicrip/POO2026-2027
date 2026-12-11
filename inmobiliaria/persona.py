# Definicion de la clase Persona
class Persona:
    def __init__(self, nombre, edad, email):
        self.nombre = nombre
        self.edad = edad
        self.email = email

    def __str__(self):
        return f"Nombre: {self.nombre}, Edad: {self.edad}, Email: {self.email}"
# crear metodos para la clase Persona
    def get_nombre(self):
        return self.nombre
    def get_edad(self):
        return self.edad
    def get_email(self):
        return self.email
    def set_nombre(self, nombre):
        self.nombre = nombre
    def set_edad(self, edad):
        self.edad = edad
    def set_email(self, email):
        self.email = email
# metodos 
    def imprimir_datos(self):
        print(f"Nombre: {self.nombre}, Edad: {self.edad}, Email: {self.email}")
# metodo para calcular la edad de la persona
    def calcular_edad(self):
        return 2026 - self.edad
# metodo para calcular el año de nacimiento de la persona
    def calcular_anio_nacimiento(self):
        return 2026 - self.edad
