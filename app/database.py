import sqlite3
from typing import Any

from app.config import DATABASE_PATH


def obtener_conexion() -> sqlite3.Connection:
    conexion = sqlite3.connect(DATABASE_PATH)
    conexion.row_factory = sqlite3.Row
    return conexion


def ejecutar_query(query: str, params: tuple = ()) -> list[dict[str, Any]]:
    """Ejecuta una consulta SELECT y devuelve una lista de diccionarios,
    lista para convertirse en JSON."""
    conexion = obtener_conexion()
    try:
        cursor = conexion.execute(query, params)
        filas = cursor.fetchall()
        return [dict(fila) for fila in filas]
    finally:
        conexion.close()