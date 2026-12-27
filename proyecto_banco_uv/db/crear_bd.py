
import sqlite3
from pathlib import Path

CARPETA = Path(__file__).parent

BASE_DATOS = CARPETA / "banco.db"
ESQUEMA = CARPETA / "banco_schema.sql"
DATOS = CARPETA / "banco_datos.sql"


def crear_base_datos():

    # Comprobar que existan los archivos SQL
    if not ESQUEMA.exists() or not DATOS.exists():
        print("ERROR: No se encontraron los archivos SQL.")
        return

    conexion = sqlite3.connect(BASE_DATOS)

    try:
        conexion.execute("PRAGMA foreign_keys = ON")

        # Crear primero las tablas
        with open(ESQUEMA, "r", encoding="utf-8") as archivo:
            esquema = archivo.read()

        conexion.executescript(esquema)

        # Insertar después los datos
        with open(DATOS, "r", encoding="utf-8") as archivo:
            datos = archivo.read()

        conexion.executescript(datos)

        # Verificar registros
        clientes = conexion.execute(
            "SELECT COUNT(*) FROM clientes"
        ).fetchone()[0]

        cuentas = conexion.execute(
            "SELECT COUNT(*) FROM cuentas"
        ).fetchone()[0]

        print("\n================================")
        print(" BANCO UV - BASE DE DATOS")
        print("================================")
        print("Base de datos creada correctamente")
        print("Clientes registrados:", clientes)
        print("Cuentas registradas:", cuentas)
        print("================================")

    except sqlite3.Error as error:
        print("Error en SQLite:", error)

    finally:
        conexion.close()


if __name__ == "__main__":
    crear_base_datos()
