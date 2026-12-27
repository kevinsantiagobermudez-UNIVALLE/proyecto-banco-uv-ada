# BANCO UV - Proyecto Final ADA

## Descripción

Banco UV es un proyecto desarrollado en Python y SQLite para aplicar conceptos de estructuras de datos y análisis de algoritmos.

El sistema permite gestionar y consultar información de clientes y cuentas bancarias, utilizando estructuras de datos y algoritmos de búsqueda y ordenamiento.

## Tecnologías utilizadas

- Python 3
- SQLite 3
- SQL
- CSV

## Funcionalidades

- Almacenamiento de clientes y cuentas mediante SQLite.
- Implementación de una lista doblemente enlazada.
- Recorrido de clientes hacia adelante y hacia atrás.
- Inserción, búsqueda y eliminación de clientes en la lista.
- Búsqueda lineal.
- Búsqueda binaria.
- Comparación de pasos de ejecución.
- Implementación propia del algoritmo Merge Sort.
- Exportación de clientes ordenados a CSV.
- Análisis de complejidad algorítmica.

## Estructura del proyecto

```text
proyecto_banco_uv/
│
├── main.py
├── lista_doble.py
├── busquedas.py
├── merge_sort.py
│
├── db/
│   ├── crear_bd.py
│   ├── banco_schema.sql
│   └── banco_datos.sql
│
├── salida/
│   └── clientes_ordenados.csv
│
├── evidencias/
│
├── README.md
└── informe_proyecto.pdf
```

## Requisitos

- Python 3.
- SQLite 3.
- Sistema operativo Windows, Linux o macOS.

El módulo `sqlite3` viene incluido en Python.

## Instalación y ejecución

Clonar el repositorio:

```bash
git clone https://github.com/kevinsantiagobermudez-UNIVALLE/proyecto-banco-uv.git
```

Ingresar a la carpeta:

```bash
cd proyecto-banco-uv
```

Crear la base de datos:

```bash
python3 db/crear_bd.py
```

Ejecutar las búsquedas:

```bash
python3 busquedas.py
```

Ejecutar Merge Sort:

```bash
python3 merge_sort.py
```

En Windows se puede utilizar `py` en lugar de `python3`.

## Análisis de algoritmos

| Algoritmo | Mejor caso | Peor caso |
|---|---|---|
| Búsqueda lineal | O(1) | O(n) |
| Búsqueda binaria | O(1) | O(log n) |
| Merge Sort | O(n log n) | O(n log n) |
| Recorrido completo de lista doble | O(n) | O(n) |

## Archivos generados

- `banco.db`: base de datos SQLite, regenerable mediante el script de creación.
- `clientes_ordenados.csv`: archivo con los clientes ordenados mediante Merge Sort.

## Autor

Estudiante: kevin santiago bermudez londoño
Institución: UNIVALLE  
Programa: Desarrollo de Software  
Asignatura: Análisis y Diseño de Algoritmos

## Propósito académico

Proyecto desarrollado con fines académicos para aplicar estructuras de datos, algoritmos de búsqueda, ordenamiento y análisis de complejidad.
