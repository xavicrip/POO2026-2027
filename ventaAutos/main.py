# clase principal para la venta de autos
from AutoNuevo import AutoNuevo
from AutoUsado import AutoUsado

# Crear instancias de AutoNuevo y AutoUsado
auto_nuevo1 = AutoNuevo("Toyota", "Corolla", 20000, 2024, garantia=True, tipo_combustible="Gasolina", transmision="Automatica")
auto_nuevo2 = AutoNuevo("Honda", "Civic", 22000, 2024, garantia=True, tipo_combustible="Diesel", transmision="Manual")  
auto_usado1 = AutoUsado("Ford", "Focus", 15000, 2020, kilometraje=50000, estado="Bueno")    
auto_usado2 = AutoUsado("Chevrolet", "Cruze", 12000, 2018, kilometraje=80000, estado="Regular")
auto_usado3 = AutoUsado("Nissan", "Sentra", 10000, 2016, kilometraje=100000, estado="Malo")

# Calcular el precio final de cada auto
precio_final_nuevo1 = auto_nuevo1.calcular_precio_final()
precio_final_nuevo2 = auto_nuevo2.calcular_precio_final()
precio_final_usado1 = auto_usado1.calcular_precio_final()
precio_final_usado2 = auto_usado2.calcular_precio_final()
precio_final_usado3 = auto_usado3.calcular_precio_final()   

# Imprimir los resultados
print(f"Precio final del auto nuevo 1 ({auto_nuevo1.marca} {auto_nuevo1.modelo}): ${precio_final_nuevo1:.2f}")
print(f"Precio final del auto nuevo 2 ({auto_nuevo2.marca} {auto_nuevo2.modelo}): ${precio_final_nuevo2:.2f}")
print(f"Precio final del auto usado 1 ({auto_usado1.marca} {auto_usado1.modelo}): ${precio_final_usado1:.2f}")
print(f"Precio final del auto usado 2 ({auto_usado2.marca} {auto_usado2.modelo}): ${precio_final_usado2:.2f}")
print(f"Precio final del auto usado 3 ({auto_usado3.marca} {auto_usado3.modelo}): ${precio_final_usado3:.2f}")