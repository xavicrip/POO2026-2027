# Clase Penhouse hereda de DepartamentoLujo
class Penhouse(DepartamentoLujo):
    def __init__(self, codigo, direccion, precio, cantidad_habitaciones, piso, tipo_lujo):
        super().__init__(codigo, direccion, precio, cantidad_habitaciones, piso)
        self.tipo_lujo = tipo_lujo

    def __str__(self):
        return f"Penhouse: {self.codigo} - Dirección: {self.direccion} - Precio: {self.precio} - Cantidad de habitaciones: {self.cantidad_habitaciones} - Piso: {self.piso} - Tipo de lujo: {self.tipo_lujo}"

    def ficha_resumen(self):
        return f"Penhouse: {self.codigo} - Dirección: {self.direccion} - Precio: {self.precio} - Cantidad de habitaciones: {self.cantidad_habitaciones} - Piso: {self.piso} - Tipo de lujo: {self.tipo_lujo} - Comisión: {self.calcular_comision()}"