from funciones import cargar_facturas, agregar_facturas, guardar_datos,buscar_cliente, mostrar_resumen

facturas = cargar_facturas()

while True:
    print("\n--- MENÚ DE FACTURACIÓN ---")
    print("1. Agregar facturas")
    print("2. Ver resumen")
    print("3. Buscar cliente")
    print("4. Guardar y salir")

    opcion = input("Elegí una opción (1-4): ").strip()

    match opcion:
        case "1":
            facturas = agregar_facturas(facturas)
        case "2":
            mostrar_resumen(facturas)
        case "3":
            buscar_cliente(facturas)
        case "4":
            guardar_datos(facturas)
            print("Datos guardados en JSON y CSV. ¡Hasta luego!")
            break
        case _:
            print("Opción inválida. Ingresá 1, 2, 3 o 4.")