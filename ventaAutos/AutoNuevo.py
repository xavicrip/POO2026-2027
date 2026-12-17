#heredar de clase VehiculoVenta
from VehiculoVenta import VehiculoVenta
# Crear la clase AutoNuevo que hereda de VehiculoVenta
class AutoNuevo(VehiculoVenta):
    def __init__(self, marca, modelo, precio, anio, vendido=False, garantia=True, tipo_combustible="Gasolina", transmision="Automatica"):
        super().__init__(marca, modelo, precio, anio, vendido)
        #atributos propios de la clase AutoNuevo
        self._garantia = garantia
        self._tipo_combustible = tipo_combustible
        self._transmision = transmision    

    def calcular_precio_final(self):
        # implmentar en funcion de tipo de combustible y transmision
        if self._tipo_combustible == "Gasolina" and self._transmision == "Automatica":
            return self._precio * 1.10
        elif self._tipo_combustible == "Gasolina" and self._transmision == "Manual":
            return self._precio * 1.05
        elif self._tipo_combustible == "Diesel" and self._transmision == "Automatica":
            return self._precio * 1.15
        elif self._tipo_combustible == "Diesel" and self._transmision == "Manual":
            return self._precio * 1.10

    #metodos propios de la clase AutoNuevo
    @property
    def garantia(self):
        return self._garantia   

    def tipo_combustible(self):
        return self._tipo_combustible

    def transmision(self):
        return self._transmision

    