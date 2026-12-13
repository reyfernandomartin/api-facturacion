from datetime import datetime

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from funciones import cargar_facturas, guardar_datos

app = FastAPI()


class FacturaEntrada(BaseModel):
    cliente: str
    subtotal: float


@app.get("/")
def inicio():
    return {"mensaje": "API de Facturación funcionando"}


@app.get("/facturas")
def listar_facturas():
    return cargar_facturas()

@app.get("/facturas/{cliente}")
def listar_cliente(cliente: str):
    facturas = cargar_facturas()
    cliente_encontrado = [fac for fac in facturas if cliente.lower().strip() in fac['cliente'].lower().strip()]
    if not cliente_encontrado:
        raise HTTPException(status_code=404, detail="No existe ninguin cliente que cumpla los requisitos de la busqueda")
    

    
    return cliente_encontrado


@app.post("/facturas")
def crear_factura(datos: FacturaEntrada):
    facturas = cargar_facturas()
    iva = round(datos.subtotal * 0.21, 2)
    total = round(datos.subtotal + iva, 2)

    nueva_factura = {
        "cliente": datos.cliente.strip(),
        "subtotal": datos.subtotal,
        "iva": iva,
        "total": total,
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }

    facturas.append(nueva_factura)
    guardar_datos(facturas)
    return nueva_factura