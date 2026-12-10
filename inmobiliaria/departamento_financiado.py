# Clase DepartamentoFinanciado
class DepartamentoFinanciado:
    def __init__(self, cuota_inicial):
        self.cuota_inicial = cuota_inicial

    def __str__(self):
        return f"Departamento Financiado: Cuota inicial: {self.cuota_inicial}"

    def simular_hipoteca(self):
        # simular con un porcentaje de la cuota inicial del departamento
        if self.cuota_inicial > 100000:
            return self.cuota_inicial * 0.10
        else:
            return self.cuota_inicial * 0.05
