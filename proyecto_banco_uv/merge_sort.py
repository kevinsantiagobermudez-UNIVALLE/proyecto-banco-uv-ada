
import sqlite3
import csv
from pathlib import Path

RUTA_BD = Path(__file__).parent / "db" / "banco.db"
CARPETA_SALIDA = Path(__file__).parent / "salida"
ARCHIVO_CSV = CARPETA_SALIDA / "clientes_ordenados.csv"


def cargar_clientes():
    """Carga los clientes desde SQLite."""
    conexion = sqlite3.connect(RUTA_BD)
    conexion.row_factory = sqlite3.Row

    try:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM clientes")
        clientes = [dict(fila) for fila in cursor.fetchall()]
        return clientes

    except sqlite3.Error as error:
        print("Error al cargar clientes:", error)
        return []

    finally:
        conexion.close()


def clave_cliente(cliente):
    """Define el orden: apellidos y luego nombre."""
    return (
        cliente["apellidos"].casefold(),
        cliente["nombre"].casefold()
    )


def merge(izquierda, derecha):
    """Combina dos listas que ya están ordenadas."""
    resultado = []
    i = 0
    j = 0

    while i < len(izquierda) and j < len(derecha):

        if clave_cliente(izquierda[i]) <= clave_cliente(derecha[j]):
            resultado.append(izquierda[i])
            i += 1

        else:
            resultado.append(derecha[j])
            j += 1

    resultado.extend(izquierda[i:])
    resultado.extend(derecha[j:])

    return resultado


def merge_sort(clientes):
    """Ordenamiento Merge Sort implementado manualmente."""

    if len(clientes) <= 1:
        return clientes[:]

    medio = len(clientes) // 2

    izquierda = merge_sort(clientes[:medio])
    derecha = merge_sort(clientes[medio:])

    return merge(izquierda, derecha)


def exportar_csv(clientes):
    """Exporta los clientes ordenados a un archivo CSV."""

    if not clientes:
        print("No hay clientes para exportar.")
        return

    CARPETA_SALIDA.mkdir(exist_ok=True)

    campos = list(clientes[0].keys())

    try:
        with open(
            ARCHIVO_CSV,
            "w",
            newline="",
            encoding="utf-8-sig"
        ) as archivo:

            escritor = csv.DictWriter(
                archivo,
                fieldnames=campos
            )

            escritor.writeheader()
            escritor.writerows(clientes)

        print("\nArchivo CSV generado correctamente.")
        print("Ubicación:", ARCHIVO_CSV)

    except OSError as error:
        print("Error al exportar CSV:", error)


def verificar_orden(clientes):
    """Comprueba que los clientes estén ordenados."""

    for i in range(len(clientes) - 1):
        if clave_cliente(clientes[i]) > clave_cliente(clientes[i + 1]):
            return False

    return True


def main():
    print("================================")
    print(" BANCO UV - MERGE SORT")
    print("================================")

    clientes = cargar_clientes()

    if not clientes:
        print("No se encontraron clientes.")
        return

    print("Clientes cargados:", len(clientes))

    clientes_ordenados = merge_sort(clientes)

    print(
        "Ordenamiento correcto:",
        verificar_orden(clientes_ordenados)
    )

    print("\n===== PRIMEROS 5 CLIENTES =====")

    for cliente in clientes_ordenados[:5]:
        print(
            cliente["apellidos"],
            cliente["nombre"],
            "| Documento:",
            cliente["documento"]
        )

    exportar_csv(clientes_ordenados)


if __name__ == "__main__":
    main()
