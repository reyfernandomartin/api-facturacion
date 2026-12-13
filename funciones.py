import json
import csv
from datetime import datetime

def calcular_iva(monto: float, alicuota: float = 0.21) -> float:
    """calcula el iva de un monto y devuelve la suma de ambos

    Args:
        monto (float): es el valor a calcularle el iva
        alicuota (0.21): es el tipo de iva que se desea calcular

    Returns:
        float: devuelve el monto original con el iva agregado
    """
    monto += monto * alicuota

    return monto

def cargar_facturas() -> list:
    """carga las facturas que se encuentran en el json en una lista de facturas para poder trabajarlo

    Returns:
        list: devuelve la lista con las facturas cargadas
    """
    try:
        with open("facturas.json", "r", encoding="utf-8") as archivo:
            facturas = json.load(archivo)
    except FileNotFoundError:
        print("Todavía no hay facturas guardadas (no se encontró facturas.json). Creando lista de facturas...")
        facturas = []
    except json.JSONDecodeError:
        print("El archivo facturas.json está vacío o dañado. Creando lista nueva...")
        facturas = []

    return facturas

def agregar_facturas(facturas: list) -> list:
    """permite agregar nuevas facturas a la lista cargada

    Args:
        facturas (list): recibe la lista de facturas previamente cargadas

    Returns:
        list: devuelve la lista de facturas con las nuevas agregadas
    """
    contador = len(facturas)
    while True:
        contador += 1
        cliente = input(f"Ingrese nombre del {contador}° cliente: ").strip()
        while len(cliente) < 3:
            cliente = input(f"El nombre del cliente debe contener al menos 3 caracteres. Reingrese el nombre del {contador}° cliente: ").strip()
        while True:
            try:
                monto = float(input("Ingrese el monto de la factura: "))
                if monto > 0:
                    monto_con_iva = round(calcular_iva(monto), 2)
                    break
                else:
                    print("El monto debe ser mayor a 0")
            except ValueError:
                print("Intente nuevamente. Debe ingresar un valor valido")

        fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        iva = (monto_con_iva - monto) 
        facturas.append({"cliente": cliente, "subtotal": monto, "iva": iva, "total": monto_con_iva, "fecha": fecha_actual},)

        respuesta = input("Desea ingresar otra factura? (s/n):").strip().lower()
        while respuesta not in ("s", "n"):
            respuesta = input("La respuesta debe ser 's' para 'SI' o 'n' para 'NO'. Desea continuar ingresando facturas?: ").strip().lower()
        
        if respuesta == "n":
            break
    return facturas

def guardar_datos(facturas: list) -> None:
    """guarda los datos de las facturas se hayan agregado o no, tanto en el json como en el csv

    Args:
        facturas (list): recibe la lista de facturas trabajada para grabarla

    Returns:
        None: no necesita retornar nada, porque hace el trabajo de grabado y finaliza la ejecucion del programa
    """
    with open("facturas.json", "w", encoding="utf-8") as archivo:
        json.dump(facturas, archivo, indent=4, ensure_ascii=False)

    with open("facturas.csv", "w", newline="", encoding="utf-8") as archivo_csv:
        campos = ["cliente", "subtotal", "iva", "total", "fecha"]
        escritor = csv.DictWriter(archivo_csv, fieldnames=campos)

        escritor.writeheader()
        escritor.writerows(facturas)
    
    return None

def mostrar_resumen(facturas: list) -> None:
    """muestra un resumen de los datos en las facturas cargadas

    Args:
        facturas (list): es la lista de facturas cargada

    Returns:
        None: no devuelve nada porque simplemenmte muestra informacion por pantalla
    """
    if not facturas:
        print("Todavia no hay facturas cargadas.")
    else:
        cantidad_de_facturas = len(facturas)
        print(f"Hay en total {cantidad_de_facturas} facturas cargadas.")
        acum_total = 0
        for fac in facturas:
            acum_total += fac['total']
        print(f"El acumulado total de facturas es de {acum_total:,.2f}")
    
    return None 

def buscar_cliente(facturas: list) -> None:
    """busca por cliente en el archivo y trae los que sean iguales al solicitado

    Args:
        facturas (list): carga la lista de facturas

    Returns:
        None: no devuelve nada porque da la informacion por pantalla
    """
    if not facturas:
        print("La lista aun no está cargada.")
    else:
        busqueda = input("Ingrese el nombre del cliente a buscar: ").strip().lower()
        encontradas = [fac for fac in facturas if busqueda in fac['cliente'].lower()]
        if not encontradas:
            print("No se encontraron clientes con ese nombre.")
        else:
            for fac in encontradas:
                print(f"Cliente: {fac['cliente']} - Monto de la factura: {fac['total']:,.2f}")
    return None