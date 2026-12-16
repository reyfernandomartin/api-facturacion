import sqlite3

DB_NAME = "facturacion.db"

def conectar():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def inicializar_db():
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS facturas(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente TEXT NOT NULL,
            subtotal REAL NOT NULL,
            iva REAL NOT NULL,
            total REAL NOT NULL,
            fecha TEXT NOT NULL)
        """)

        conn.commit()

def listar_facturas() -> list[dict]:
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id, cliente, subtotal, iva, total, fecha
            FROM facturas
            """)
        filas = cursor.fetchall()
        
    return [dict(fila) for fila in filas]

def buscar_por_cliente(cliente: str, exacto: bool = False) -> list[dict]:
    with conectar() as conn:
        cursor = conn.cursor()
        if exacto:
            cursor.execute("""
                SELECT id, cliente, subtotal, iva, total, fecha
                FROM facturas
                WHERE LOWER(cliente) = ?
            """, (cliente.lower(),))
        else:    
            patron = f"%{cliente.lower()}%"
            cursor.execute("""
                SELECT id, cliente, subtotal, iva, total, fecha
                FROM facturas
                WHERE LOWER(cliente) LIKE ?
                """, (patron,))
        filas = cursor.fetchall()
    return [dict(fila) for fila in filas]

def insertar_factura(cliente: str, subtotal: float, iva: float, total: float, fecha: str) -> dict:
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("""
        INSERT INTO facturas(cliente, subtotal, iva, total, fecha)
        VALUES (?, ?, ?, ?, ?)
        RETURNING *
        """, (cliente, subtotal, iva, total, fecha))
        fila = cursor.fetchone()
        conn.commit()
    return dict(fila)

def eliminar_factura(factura_id: int) -> dict | None:
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("""
        DELETE FROM facturas
        WHERE id = ?
        RETURNING *
        """,(factura_id,))
        fila = cursor.fetchone()
        conn.commit()
    return dict(fila) if fila else None