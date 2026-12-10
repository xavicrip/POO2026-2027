# Clase DepartamentoFinanciado
class DepartamentoFinanciado():
    def __init__(self,  cuota_inicial):
        self.cuota_inicial = cuota_inicial

    def __str__(self):
        return f"Departamento Financiado: {self.codigo} - Dirección: {self.direccion} - Precio: {self.precio} - Cantidad de habitaciones: {self.cantidad_habitaciones} - Piso: {self.piso} - Cuota inicial: {self.cuota_inicial}"

    # propio metodo para simular hipoteca
    def simular_hipoteca(self):
        # simular con un porcentaje del 10% de la cuota inicial del departamento
        if self.cuota_inicial > 100000:
            return self.cuota_inicial * 0.10
        else:
            return self.cuota_inicial * 0.05
    