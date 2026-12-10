# Clase Vivienda
from inmueble import Inmueble

class Vivienda(Inmueble):
    def __init__(self, codigo, direccion, precio, cantidad_habitaciones):
        super().__init__(codigo, direccion, precio)
        self.cantidad_habitaciones = cantidad_habitaciones

    def __str__(self):
            return f"Vivienda: {self.codigo} - Dirección: {self.direccion} - Precio: {self.precio} - Cantidad de habitaciones: {self.cantidad_habitaciones}"

    def calcular_comision(self):
        # calcular la comision de la vivienda por cantidad de habitaciones
        if self.cantidad_habitaciones > 3:
            return self.precio * 0.15
        else:
            return self.precio * 0.47
    