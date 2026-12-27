
import sqlite3
import math
from pathlib import Path

RUTA_BD = Path(__file__).parent / "db" / "banco.db"


def cargar_clientes():
    """Carga los clientes ordenados por documento desde SQLite."""
    conexion = sqlite3.connect(RUTA_BD)
    conexion.row_factory = sqlite3.Row

    try:
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT documento, nombre, apellidos
            FROM clientes
            ORDER BY documento
        """)

        clientes = [dict(fila) for fila in cursor.fetchall()]
        return clientes

    except sqlite3.Error as error:
        print("Error al cargar clientes:", error)
        return []

    finally:
        conexion.close()


def busqueda_lineal(clientes, documento):
    """Busca un documento revisando uno por uno."""
    pasos = 0

    for cliente in clientes:
        pasos += 1

        if cliente["documento"] == documento:
            return cliente, pasos

    return None, pasos


def busqueda_binaria(clientes, documento):
    """Busca un documento mediante búsqueda binaria."""
    izquierda = 0
    derecha = len(clientes) - 1
    pasos = 0

    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        pasos += 1

        documento_medio = clientes[medio]["documento"]

        if documento_medio == documento:
            return clientes[medio], pasos

        elif documento < documento_medio:
            derecha = medio - 1

        else:
            izquierda = medio + 1

    return None, pasos

def analizar_crecimiento(clientes):
    print("\n================================")
    print(" ANALISIS DE CRECIMIENTO")
    print("================================")

    cantidades = [10, 20, 30, 40, 50]

    print(
        f"{'Clientes':<12}"
        f"{'Lineal':<12}"
        f"{'Binaria':<12}"
        f"{'log2(n)':<12}"
    )

    for n in cantidades:
        if n > len(clientes):
            continue

        # Tomar los primeros n clientes
        muestra = clientes[:n]

        # Documento inexistente para probar el peor caso
        documento = "99999999"

        # Ejecutar ambos algoritmos
        _, pasos_lineales = busqueda_lineal(
            muestra, documento
        )

        _, pasos_binarios = busqueda_binaria(
            muestra, documento
        )

        logaritmo = math.log2(n)

        print(
            f"{n:<12}"
            f"{pasos_lineales:<12}"
            f"{pasos_binarios:<12}"
            f"{logaritmo:<12.2f}"
        )
        
def main():
    clientes = cargar_clientes()

    if not clientes:
        print("No hay clientes para buscar.")
        return

    print("================================")
    print(" BANCO UV - BUSQUEDAS")
    print("================================")

    documento = input("Ingrese el documento a buscar: ").strip()

    # Búsqueda lineal
    resultado_lineal, pasos_lineal = busqueda_lineal(
        clientes, documento
    )

    # Búsqueda binaria
    resultado_binaria, pasos_binaria = busqueda_binaria(
        clientes, documento
    )

    print("\n===== BUSQUEDA LINEAL =====")

    if resultado_lineal:
        print("Cliente encontrado:", resultado_lineal)
    else:
        print("Cliente no encontrado.")

    print("Pasos realizados:", pasos_lineal)

    print("\n===== BUSQUEDA BINARIA =====")

    if resultado_binaria:
        print("Cliente encontrado:", resultado_binaria)
    else:
        print("Cliente no encontrado.")

    print("Pasos realizados:", pasos_binaria)

    print("\n===== COMPARACION =====")
    print("Cantidad de clientes:", len(clientes))
    print("Pasos búsqueda lineal:", pasos_lineal)
    print("Pasos búsqueda binaria:", pasos_binaria)
    analizar_crecimiento(clientes)

if __name__ == "__main__":
    

    main()
