#main del programa

if __name__ == "__main__":
    print("Bienvenido al programa de inmobiliaria")
    #crear un menu para el usuario
    menu = """
    """ 
    print(menu)
    opcion = input("Ingrese una opcion: ")
    if opcion == "1":
        print("Crear un nuevo inmueble")
    elif opcion == "2":
        print("Ver todos los inmuebles")
    elif opcion == "3":
        print("Ver un inmueble específico")
    elif opcion == "4":
        print("Salir")
    else:
        print("Opción inválida")
    #crear un bucle para que el usuario pueda elegir una opcion hasta que elija salir
    while opcion != "4":
        opcion = input("Ingrese una opcion: ")
        if opcion == "1":
            print("Crear un nuevo inmueble")
        elif opcion == "2":
            print("Ver todos los inmuebles")
        elif opcion == "3":
            print("Ver un inmueble específico")
        elif opcion == "4":
            print("Salir")
    print("Gracias por usar el programa de inmobiliaria")   
    exit()  

    # Usar las clases y metodos de las clases para crear un inmueble
    inmueble = Inmueble(1, "Calle Falsa 123", 100000)
    print(inmueble.ficha_resumen())
    vivienda = Vivienda(2, "Calle Falsa 123", 100000, 3)
    print(vivienda.ficha_resumen())
    departamento_lujo = DepartamentoLujo(3, "Calle Falsa 123", 100000, 3, 5)
    print(departamento_lujo.ficha_resumen())
    departamento_financiado = DepartamentoFinanciado(4, "Calle Falsa 123", 100000, 3, 5, 100000)
    print(departamento_financiado.ficha_resumen())
    departamento_asegurado = DepartamentoAsegurado("Horizonte") 
    print(departamento_asegurado.cotizar_seguro())
    penhouse = Penhouse(4, "Calle Falsa 123", 100000, 3, 5, "Lujo")
    print(penhouse.ficha_resumen())
    #objeto de departamento financiado asegurado y lujo en un solo objeto
    departamento_financiado = DepartamentoFinanciado(20000)
    print(departamento_financiado.simular_hipoteca())



    