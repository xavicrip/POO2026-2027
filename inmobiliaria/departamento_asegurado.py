# Clase DepartamentoAsegurado
class DepartamentoAsegurado:
    def __init__(self, aseguradora):
        self.aseguradora = aseguradora

    def __str__(self):
        return f"Departamento Asegurado: Aseguradora: {self.aseguradora}"

    def cotizar_seguro(self):
        precio = getattr(self, "precio", None)
        if precio is None:
            return f"Cotización pendiente con la aseguradora {self.aseguradora}"
        prima = precio * 0.02
        return f"Aseguradora {self.aseguradora}: prima anual {prima}"
