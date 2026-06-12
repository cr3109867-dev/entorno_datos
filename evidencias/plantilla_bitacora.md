# Plantilla de bitácora técnica
## Laboratorio avanzado Semana 13

### Datos del estudiante
Nombre: Cristian Ramírez
Grupo:noche
Fecha: 11/06/2026
Entorno utilizado: Visual Studio Code
Sistema operativo: Windows 10
Versión de Python: 3.14.4

## 1. Registro general de acciones
| Nº | Acción realizada            | Comando usado                        | Resultado obtenido             | Evidencia  | Observación                          |
| -- | --------------------------- | ------------------------------------ | ------------------------------ | ---------- | ------------------------------------ |
| 1  | Abrí el proyecto en VS Code | No aplica                            | Proyecto cargado correctamente | Captura 1  | Se identificaron carpetas y archivos |
| 2  | Verifiqué Python            | python --version                     | Python detectado correctamente | Captura 2  | Entorno listo                        |
| 3  | Creé entorno virtual        | python -m venv .venv                 | Entorno creado                 | Captura 3  | Aislamiento de dependencias          |
| 4  | Instalé dependencias        | pip install -r requirements.txt      | Instalación exitosa            | Captura 4  | Librerías disponibles                |
| 5  | Ejecuté verificación        | python src/00_verificar_entorno.py   | Validación exitosa             | Captura 5  | Sin errores                          |
| 6  | Exploré datos               | python src/01_explorar_datos.py      | Información de CSV mostrada    | Captura 6  | Se identificaron registros           |
| 7  | Analicé producción          | python src/02_analizar_produccion.py | Estadísticas generadas         | Captura 7  | Datos procesados                     |
| 8  | Generé reporte              | python src/03_generar_reporte.py     | Reporte generado               | Captura 8  | Archivo creado                       |
| 9  | Comparé entorno             | python src/04_comparar_entorno.py    | Comparación mostrada           | Captura 9  | Evaluación técnica                   |
| 10 | Depuré errores              | python src/05_script_con_errores.py  | Error corregido                | Captura 10 | Script funcionando                   |
| 11 | Completé reto               | python src/06_reto_estudiante.py     | Reportes CSV generados         | Captura 11 | Actividad finalizada                 |


---

## 2. Registro de errores y depuración

| Nº | Mensaje de error            | Línea aproximada | Causa                        | Solución                   |
| -- | --------------------------- | ---------------- | ---------------------------- | -------------------------- |
| 1  | KeyError: litros_producidos | 15               | Nombre de columna incorrecto | Cambiado por litros        |
| 2  | SyntaxError                 | 20               | Paréntesis faltante          | Se agregó el paréntesis    |
| 3  | Conversión de datos         | Reto estudiante  | Datos como texto             | Se utilizó pd.to_numeric() |


## 3. Resultados principales encontrados
Archivo con más registros: ventas_productos.csv
Finca con mayor producción de leche: Según resultado obtenido en consola
Cantidad de registros sospechosos: Según resultado mostrado por el script
Producto con mayor valor de ventas: Según reporte generado
Archivos generados:
reto_ventas_por_producto.csv
reto_maiz_por_finca.csv
reporte_tecnico_semana13.txt
## 4 Reflexión técnica final
1. ¿Qué aprendiste?

Aprendí a configurar un entorno de desarrollo en Visual Studio Code, ejecutar scripts Python, analizar archivos CSV y corregir errores de programación.

2. ¿Qué comando fue más importante?

pip install -r requirements.txt, porque permitió instalar todas las dependencias necesarias para ejecutar el proyecto.

3. ¿Qué error fue más difícil?

La identificación de columnas incorrectas dentro de los DataFrames de Pandas.

5. ¿Qué utilidad tiene trabajar con CSV grandes?

Permite analizar información real, generar reportes y obtener métricas útiles para la toma de decisiones.

6. Recomendarías este entorno?

Sí, porque Visual Studio Code es ligero, fácil de usar y compatible con Python y análisis de datos.