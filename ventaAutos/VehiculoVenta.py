# Crear la clase Abstracta VehiculoVenta
from abc import ABC, abstractmethod

class VehiculoVenta(ABC):
    def __init__(self, marca, modelo, precio, anio, vendido=False):
        self._marca = marca
        self._modelo = modelo
        self._precio = precio
        self._anio = anio
        self._vendido = vendido

    @property
    def marca(self):
        return self._marca

    @property
    def modelo(self):
        return self._modelo

    @property
    def precio(self):
        return self._precio

    @property
    def anio(self):
        return self._anio
    
    # agregamos metodos no abstractos: vendido, aplicar_descuento, vender

    @property
    def vendido(self)->bool:
        return self._vendido

    def aplicar_descuento(self, porcentaje):
        if porcentaje < 0 or porcentaje > 100:
            raise ValueError("El porcentaje debe estar entre 0 y 100")
        descuento = self._precio * (porcentaje / 100)
        self._precio -= descuento

    def vender(self):
        if self._vendido:
            raise ValueError("El vehículo ya ha sido vendido")
        self._vendido = True


    @abstractmethod
    def calcular_precio_final(self):
        pass