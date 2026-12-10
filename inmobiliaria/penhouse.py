# Clase Penhouse: herencia multinivel y múltiple
from departamento_lujo import DepartamentoLujo
from departamento_financiado import DepartamentoFinanciado
from departamento_asegurado import DepartamentoAsegurado

class Penhouse(DepartamentoLujo, DepartamentoFinanciado, DepartamentoAsegurado):
    def __init__(self, codigo, direccion, precio, cantidad_habitaciones, piso, tipo_lujo, cuota_inicial, aseguradora):
        DepartamentoLujo.__init__(self, codigo, direccion, precio, cantidad_habitaciones, piso)
        DepartamentoFinanciado.__init__(self, cuota_inicial)
        DepartamentoAsegurado.__init__(self, aseguradora)
        self.tipo_lujo = tipo_lujo

    def __str__(self):
        return f"Penhouse: {self.codigo} - Dirección: {self.direccion} - Precio: {self.precio} - Cantidad de habitaciones: {self.cantidad_habitaciones} - Piso: {self.piso} - Tipo de lujo: {self.tipo_lujo}"

    def ficha_resumen(self):
        return (
            f"Penhouse: {self.codigo} - Dirección: {self.direccion} - Precio: {self.precio} "
            f"- Cantidad de habitaciones: {self.cantidad_habitaciones} - Piso: {self.piso} "
            f"- Tipo de lujo: {self.tipo_lujo} - Comisión: {self.calcular_comision()} "
            f"- Cuota inicial: {self.cuota_inicial} - Hipoteca: {self.simular_hipoteca()} "
            f"- {self.cotizar_seguro()}"
        )
