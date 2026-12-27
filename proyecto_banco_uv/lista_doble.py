
import sqlite3
from pathlib import Path


# Ruta de la base de datos
RUTA_BD = Path(__file__).parent / "db" / "banco.db"


# ==========================================
# CLASE NODO
# ==========================================

class Nodo:

    def __init__(self, datos):
        self.datos = datos
        self.anterior = None
        self.siguiente = None


# ==========================================
# LISTA DOBLEMENTE ENLAZADA
# ==========================================

class ListaDoble:

    def __init__(self):
        self.cabeza = None
        self.cola = None
        self.tamano = 0

    # Insertar un cliente al final
    def insertar(self, datos):

        nuevo = Nodo(datos)

        if self.cabeza is None:
            self.cabeza = nuevo
            self.cola = nuevo

        else:
            nuevo.anterior = self.cola
            self.cola.siguiente = nuevo
            self.cola = nuevo

        self.tamano += 1

    # Cargar clientes desde SQLite
    def cargar_desde_bd(self):

        conexion = sqlite3.connect(RUTA_BD)
        conexion.row_factory = sqlite3.Row

        try:
            cursor = conexion.cursor()

            cursor.execute(
                "SELECT * FROM clientes ORDER BY id"
            )

            clientes = cursor.fetchall()

            for cliente in clientes:
                self.insertar(dict(cliente))

            print("\nClientes cargados correctamente:", len(clientes))

        except sqlite3.Error as error:
            print("Error al cargar clientes:", error)

        finally:
            conexion.close()

    # Recorrer desde la cabeza hasta la cola
    def mostrar_adelante(self):

        actual = self.cabeza

        print("\n===== RECORRIDO ADELANTE =====")

        if actual is None:
            print("La lista está vacía.")
            return

        while actual is not None:

            datos = actual.datos

            print(
                f"Documento: {datos['documento']} | "
                f"Nombre: {datos['nombre']} | "
                f"Apellidos: {datos['apellidos']}"
            )

            actual = actual.siguiente

    # Recorrer desde la cola hasta la cabeza
    def mostrar_atras(self):

        actual = self.cola

        print("\n===== RECORRIDO HACIA ATRÁS =====")

        if actual is None:
            print("La lista está vacía.")
            return

        while actual is not None:

            datos = actual.datos

            print(
                f"Documento: {datos['documento']} | "
                f"Nombre: {datos['nombre']} | "
                f"Apellidos: {datos['apellidos']}"
            )

            actual = actual.anterior

    # Buscar cliente por documento
    def buscar(self, documento):

        actual = self.cabeza

        while actual is not None:

            if str(actual.datos['documento']) == str(documento):
                return actual

            actual = actual.siguiente

        return None

    # Eliminar cliente de la lista
    def eliminar(self, documento, confirmacion):

        if confirmacion.lower() != "s":
            print("Eliminación cancelada.")
            return False

        actual = self.buscar(documento)

        if actual is None:
            print("Cliente no encontrado.")
            return False

        # Si es el primer nodo
        if actual.anterior is None:
            self.cabeza = actual.siguiente

        else:
            actual.anterior.siguiente = actual.siguiente

        # Si es el último nodo
        if actual.siguiente is None:
            self.cola = actual.anterior

        else:
            actual.siguiente.anterior = actual.anterior

        self.tamano -= 1

        print("Cliente eliminado de la lista correctamente.")

        return True

    # Consultar cliente y sus cuentas
    def consultar_cliente(self, documento):

        nodo = self.buscar(documento)

        if nodo is None:
            print("Cliente no encontrado.")
            return

        datos = nodo.datos

        print("\n===== INFORMACIÓN DEL CLIENTE =====")

        for campo, valor in datos.items():
            print(f"{campo}: {valor}")

        conexion = sqlite3.connect(RUTA_BD)
        conexion.row_factory = sqlite3.Row

        try:
            cursor = conexion.cursor()

            cursor.execute(
                "SELECT * FROM cuentas WHERE cliente_id = ?",
                (datos['id'],)
            )

            cuentas = cursor.fetchall()

            print("\n===== CUENTAS DEL CLIENTE =====")

            if not cuentas:
                print("Este cliente no tiene cuentas.")

            for cuenta in cuentas:

                print(
                    f"Número: {cuenta['numero_cuenta']} | "
                    f"Tipo: {cuenta['tipo']} | "
                    f"Saldo: ${cuenta['saldo']}"
                )

        except sqlite3.Error as error:
            print("Error al consultar cuentas:", error)

        finally:
            conexion.close()

    # Mostrar cantidad de clientes
    def cantidad(self):
        return self.tamano
