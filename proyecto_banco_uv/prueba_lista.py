
from lista_doble import ListaDoble


# Crear lista
lista = ListaDoble()

# Cargar clientes desde SQLite
lista.cargar_desde_bd()

# Mostrar cantidad
print("\nTotal de clientes:", lista.cantidad())

# Recorrer hacia adelante
lista.mostrar_adelante()

# Recorrer hacia atrás
lista.mostrar_atras()

# Buscar un cliente
documento = input("\nIngrese el documento a buscar: ")

cliente = lista.buscar(documento)

if cliente:
    print("\nCliente encontrado:")
    print(cliente.datos)
else:
    print("\nCliente no encontrado.")

# Consultar cliente y cuentas
lista.consultar_cliente(documento)




# =================================
# PRUEBA DE INSERCION Y ELIMINACION
# =================================

# Insertar un cliente de prueba en memoria
cliente_prueba = {
    "id": 999,
    "documento": "99999999",
    "nombre": "Cliente",
    "apellidos": "De Prueba",
    "telefono": "3000000000",
    "correo": "prueba@banco.uv",
    "fecha_registro": "2026-12-26"
}

lista.insertar(cliente_prueba)

print("\nCliente de prueba insertado.")
print("Cantidad actual:", lista.cantidad())

# Eliminar cliente de prueba con confirmación
confirmacion = input(
    "\n¿Desea eliminar el cliente de prueba? (s/n): "
)

lista.eliminar("99999999", confirmacion)

print("Cantidad final:", lista.cantidad())
