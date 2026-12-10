# Clase DepartamentoLujo
from vivienda import Vivienda

class DepartamentoLujo(Vivienda):
    def __init__(self, codigo, direccion, precio, cantidad_habitaciones, piso):
        super().__init__(codigo, direccion, precio, cantidad_habitaciones)
        self.piso = piso
    def __str__(self):
        return f"Departamento Lujo: {self.codigo} - Dirección: {self.direccion} - Precio: {self.precio} - Cantidad de habitaciones: {self.cantidad_habitaciones} - Piso: {self.piso}"

    def calcular_comision(self):
        # calcular la comision de la vivienda por cantidad de habitaciones y piso
        if self.cantidad_habitaciones > 3 and self.piso > 5:
            return self.precio * 0.25
        else:
            return self.precio * 0.15
    def ficha_resumen(self):
        return f"Departamento Lujo: {self.codigo} - Dirección: {self.direccion} - Precio: {self.precio} - Cantidad de habitaciones: {self.cantidad_habitaciones} - Piso: {self.piso} - Comisión: {self.calcular_comision()}"