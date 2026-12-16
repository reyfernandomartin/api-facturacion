from datetime import datetime

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

import database

app = FastAPI()
database.inicializar_db()

class FacturaEntrada(BaseModel):
    cliente: str
    subtotal: float

@app.get("/")
def inicio():
    return {"mensaje": "API de Facturación funcionando"}


@app.get("/facturas")
def listar_facturas():
    return database.listar_facturas()

@app.get("/facturas/{cliente}")
def listar_cliente(cliente: str, exacto: bool = False):
    lista_cliente = database.buscar_por_cliente(cliente, exacto=exacto)
    if not lista_cliente:
        raise HTTPException(status_code=404, detail="No existe ningun cliente que cumpla los requisitos de la busqueda")
        
    return lista_cliente

@app.post("/facturas")
def crear_factura(factura: FacturaEntrada):
    iva = round(factura.subtotal * 0.21, 2)
    total = round(factura.subtotal + iva, 2)
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    return database.insertar_factura(cliente=factura.cliente, subtotal=factura.subtotal, iva=iva, total=total, fecha=fecha)

@app.delete("/facturas/{factura_id}")
def eliminar_factura(factura_id: int):
    eliminada = database.eliminar_factura(factura_id)
    if not eliminada:
        raise HTTPException(
            status_code=404, detail=f"No existe la factura con el id: {factura_id}"
        )
    
    return {"mensaje": "Factura eliminada", "factura": eliminada}