"""
06_reto_estudiante.py

Reto avanzado del estudiante.

Este archivo está incompleto a propósito. Debes completar las secciones marcadas con TODO.
El reto consiste en analizar ventas y cosecha de maíz usando como referencia los scripts anteriores.

Resultado esperado:
- reportes/reto_ventas_por_producto.csv
- reportes/reto_maiz_por_finca.csv
"""

# BLOQUE 1: importaciones.
from pathlib import Path
import pandas as pd

# BLOQUE 2: rutas del proyecto.
BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
REPORT_DIR = BASE_DIR / "reportes"
REPORT_DIR.mkdir(exist_ok=True)

# BLOQUE 3: carga de datos.
# ventas contiene información económica.
# maiz contiene información agrícola por finca y lote.
ventas = pd.read_csv(DATA_DIR / "ventas_productos.csv")
maiz = pd.read_csv(DATA_DIR / "cosecha_maiz.csv")

print("=== Reto del estudiante: ventas y cosecha de maíz ===")
print("Completa los TODO del archivo y ejecuta nuevamente.\n")

# TODO 1
ventas["precio_unitario_cop"] = pd.to_numeric(
    ventas["precio_unitario_cop"],
    errors="coerce"
)

ventas["cantidad"] = pd.to_numeric(
    ventas["cantidad"],
    errors="coerce"
)

# TODO 2
ventas["valor_total_cop"] = (
    ventas["cantidad"] *
    ventas["precio_unitario_cop"]
)

# TODO 3
ventas_por_producto = (
    ventas.groupby("producto")["valor_total_cop"]
    .sum()
    .reset_index()
)

print("\nVentas por producto:")
print(ventas_por_producto.head())

# TODO 4
ventas_por_producto.to_csv(
    REPORT_DIR / "reto_ventas_por_producto.csv",
    index=False,
    encoding="utf-8"
)

# TODO 5
maiz["kilos_cosechados"] = pd.to_numeric(
    maiz["kilos_cosechados"],
    errors="coerce"
)

maiz_por_finca = (
    maiz.groupby("finca")["kilos_cosechados"]
    .sum()
    .reset_index()
)

print("\nMaíz por finca:")
print(maiz_por_finca.head())

# TODO 6
maiz_por_finca.to_csv(
    REPORT_DIR / "reto_maiz_por_finca.csv",
    index=False,
    encoding="utf-8"
)

print("\nReportes generados correctamente.")

print("Reto pendiente por completar.")
print("Cuando termines, este script debe generar dos archivos CSV en la carpeta reportes.")
print("Registra en tu bitácora qué TODO completaste y qué errores encontraste.")
