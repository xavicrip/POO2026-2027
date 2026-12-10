# Clase Inmueble
class Inmueble:
    def __init__(self, codigo, direccion, precio):
        self.codigo = codigo
        self.direccion = direccion
        self.precio = precio

    def __str__(self):
        return f"Inmueble: {self.codigo} - Dirección: {self.direccion} - Precio: {self.precio}"
# metododos del inmueble (poliformico y herencia)
    def calcular_comision(self): #poliformico
        return self.precio * 0.05
    def ficha_resumen(self):
        return f"Inmueble: {self.codigo} - Dirección: {self.direccion} - Precio: {self.precio} - Comisión: {self.calcular_comision()}"

