# main del programa
from inmueble import Inmueble
from vivienda import Vivienda
from departamento_lujo import DepartamentoLujo
from departamento_financiado import DepartamentoFinanciado
from departamento_asegurado import DepartamentoAsegurado
from penhouse import Penhouse

inmuebles = []


def leer_numero(mensaje):
    while True:
        valor = input(mensaje)
        try:
            return float(valor)
        except ValueError:
            print("Ingrese un número válido")


def crear_inmueble():
    print("1. Inmueble")
    print("2. Vivienda")
    print("3. Departamento de lujo")
    print("4. Penhouse (lujo, financiado y asegurado)")
    print("5. Solo financiamiento")
    print("6. Solo seguro")
    tipo = input("Tipo de inmueble: ")

    if tipo == "5":
        cuota_inicial = leer_numero("Cuota inicial: ")
        departamento = DepartamentoFinanciado(cuota_inicial)
        print(departamento)
        print(f"Hipoteca simulada: {departamento.simular_hipoteca()}")
        return

    if tipo == "6":
        aseguradora = input("Aseguradora: ")
        departamento = DepartamentoAsegurado(aseguradora)
        print(departamento)
        print(departamento.cotizar_seguro())
        return

    codigo = input("Código: ")
    direccion = input("Dirección: ")
    precio = leer_numero("Precio: ")

    if tipo == "1":
        inmueble = Inmueble(codigo, direccion, precio)
    elif tipo == "2":
        habitaciones = int(leer_numero("Cantidad de habitaciones: "))
        inmueble = Vivienda(codigo, direccion, precio, habitaciones)
    elif tipo == "3":
        habitaciones = int(leer_numero("Cantidad de habitaciones: "))
        piso = int(leer_numero("Piso: "))
        inmueble = DepartamentoLujo(codigo, direccion, precio, habitaciones, piso)
    elif tipo == "4":
        habitaciones = int(leer_numero("Cantidad de habitaciones: "))
        piso = int(leer_numero("Piso: "))
        tipo_lujo = input("Tipo de lujo: ")
        cuota_inicial = leer_numero("Cuota inicial: ")
        aseguradora = input("Aseguradora: ")
        inmueble = Penhouse(
            codigo, direccion, precio, habitaciones, piso,
            tipo_lujo, cuota_inicial, aseguradora
        )
    else:
        print("Tipo inválido")
        return

    inmuebles.append(inmueble)
    print("Inmueble creado")
    print(inmueble.ficha_resumen())


def ver_todos():
    if not inmuebles:
        print("No hay inmuebles registrados")
        return
    for inmueble in inmuebles:
        print(inmueble.ficha_resumen())


def ver_uno():
    codigo = input("Código del inmueble: ")
    for inmueble in inmuebles:
        if str(inmueble.codigo) == codigo:
            print(inmueble.ficha_resumen())
            return
    print("Inmueble no encontrado")


if __name__ == "__main__":
    print("Bienvenido al programa de inmobiliaria")
    menu = """
    1. Crear un nuevo inmueble
    2. Ver todos los inmuebles
    3. Ver un inmueble específico
    4. Salir
    """
    opcion = ""
    while opcion != "4":
        print(menu)
        opcion = input("Ingrese una opcion: ")
        if opcion == "1":
            crear_inmueble()
        elif opcion == "2":
            ver_todos()
        elif opcion == "3":
            ver_uno()
        elif opcion == "4":
            print("Gracias por usar el programa de inmobiliaria")
        else:
            print("Opción inválida")
