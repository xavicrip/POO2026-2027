# Autos Usados hereda de vehiculoVenta
from VehiculoVenta import VehiculoVenta

class AutoUsado(VehiculoVenta):
    def __init__(self, marca, modelo, precio, anio, vendido=False, kilometraje=0, estado="Bueno"):
        super().__init__(marca, modelo, precio, anio, vendido)
        self._kilometraje = kilometraje
        self._estado = estado

    def calcular_precio_final(self):
        if self._estado == "Bueno":
            return self._precio * 0.8
        elif self._estado == "Regular":
            return self._precio * 0.6
        elif self._estado == "Malo":
            return self._precio * 0.4

    @property
    def kilometraje(self):
        return self._kilometraje

    @property
    def estado(self):
        return self._estado