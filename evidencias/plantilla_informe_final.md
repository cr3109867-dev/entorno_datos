# Plantilla de informe final
## Laboratorio avanzado Semana 13

## Portada

- Nombre del estudiante:
- Grupo:
- Fecha:
- Entorno usado:
- Sistema operativo:

---

## 1. Introducción

Explica brevemente qué hiciste en el laboratorio y cuál fue el objetivo técnico de la actividad.

R/El objetivo de este laboratorio fue preparar un entorno de desarrollo en Visual Studio Code para ejecutar scripts Python orientados al análisis de datos agrícolas. Se trabajó con archivos CSV, generación de reportes y corrección de errores de programación utilizando herramientas de análisis de datos.

---

## 2. Evidencias de navegación del entorno

Incluye capturas de:

- Proyecto abierto en VS Code.
- Carpetas `data`, `src`, `reportes`, `evidencias` y `docs`.
- Terminal integrada.

Explica qué función cumple cada carpeta.


R/ Evidencias de navegación del entorno
Carpetas del proyecto

data/
Contiene los archivos CSV utilizados como fuente de datos.

src/
Contiene los scripts Python del laboratorio.

reportes/
Almacena los archivos generados automáticamente.

docs/
Incluye documentación técnica y material de apoyo.

evidencias/
Contiene bitácoras, capturas e informe final.



---

## 3. Preparación del entorno

- Se verificó la versión de Python instalada mediante: python --version

- Posteriormente se creó el entorno virtual:
python -m venv .venv

- Y se instalaron las dependencias:
pip install -r requirements.txt

La preparación del entorno garantiza que todas las librerías requeridas funcionen correctamente.
---

## 4. Exploración de datos

Incluye evidencia de `01_explorar_datos.py` y responde: se ejecuto python src/01_explorar_datos.py

- ¿Qué archivos se exploraron?
Archivos explorados:

clima_vereda.csv
cosecha_maiz.csv
inventario_animales.csv
produccion_leche.csv
ventas_productos.csv
- ¿Cuál tenía más registros?
El archivo con más registros fue:

produccion_leche.csv con 10.000 filas.

| Archivo                 | Registros |
| ----------------------- | --------- |
| produccion_leche.csv    | 10.000    |
| ventas_productos.csv    | 9.000     |
| cosecha_maiz.csv        | 7.000     |
| clima_vereda.csv        | 3.650     |
| inventario_animales.csv | 2.500     |


- ¿Qué columnas te parecieron más importantes?
Producción de leche
finca
litros
fecha
temperatura_c

Estas permiten analizar la producción por finca y las condiciones ambientales.

Cosecha de maíz
finca
kilos_cosechados
humedad_grano_pct
estado_cultivo

Son claves para medir productividad agrícola.

Inventario de animales
codigo_animal
raza
peso_kg
estado_sanitario

Permiten controlar el estado y características del ganado.

Ventas de productos
producto
cantidad
precio_unitario_cop
medio_pago

Sirven para calcular ingresos y comportamiento comercial.

Clima de la vereda
temperatura_promedio_c
lluvia_mm
humedad_relativa_pct

Ayudan a relacionar el clima con la producción agrícola.

- ¿Qué datos faltantes o problemas observaste?
Durante la exploración se identificaron algunos valores faltantes:
| Archivo              | Columna             | Valores faltantes |
| -------------------- | ------------------- | ----------------- |
| produccion_leche.csv | litros              | 20                |
| cosecha_maiz.csv     | kilos_cosechados    | 29                |
| ventas_productos.csv | precio_unitario_cop | 15                |

Además:

-Los archivos inventario_animales.csv y clima_vereda.csv no presentaron valores faltantes.

-Los datos faltantes podrían afectar cálculos de promedios, sumatorias y reportes si no se corrigen previamente.

-Es recomendable limpiar o completar estos registros antes de realizar análisis avanzados.

---

## 5. Análisis y reportes

Incluye evidencia de:

- `02_analizar_produccion.py`
- `03_generar_reporte.py`
- archivos generados en la carpeta `reportes`.

Explica los resultados principales.

R/ ## 5. Análisis y reportes

Se ejecutó el script:

python src/02_analizar_produccion.py

Resultados obtenidos:

- Registros cargados: 10.000
- Registros sospechosos detectados: 73
- Registros válidos utilizados: 9.927
- Producción total: 107.711,85 litros
- Promedio por registro: 10,85 litros

Producción por finca:

- Los Guaduales: 13.993,80 litros
- Santa Lucia: 13.710,42 litros
- La Esperanza: 13.589,55 litros
- El Roble: 13.507,97 litros
- Buenos Aires: 13.369,92 litros
- San Miguel: 13.252,65 litros
- El Progreso: 13.191,46 litros
- La Pradera: 13.096,08 litros

La finca con mayor producción fue Los Guaduales con 13.993,80 litros.

Archivos generados:

- resumen_produccion_por_finca.csv
- registros_sospechosos_leche.csv
- grafico_produccion_por_finca.png

---

## 6. Depuración de errores

Incluye:

- captura del error antes de corregir;
- explicación del error;
- captura después de corregir;
- tabla de errores documentados.

antes estaba asi: print("Promedio de leche:", df["litros"].mean()

y le faltaba solo por cerrar  un parentesis por eso daba error


## tabla de errores encontrados

| Error                            | Causa                                               | Solución                         |
| -------------------------------- | --------------------------------------------------- | -------------------------------- |
| KeyError por columna inexistente | Se utilizó `litros_producidos` en lugar de `litros` | Corregir el nombre de la columna |
| SyntaxError                      | Faltaba cerrar un paréntesis                        | Agregar el paréntesis faltante   |
| Datos faltantes en CSV           | Existían valores nulos en algunas columnas          | Conversión y limpieza con Pandas |

---

## 7. Comparación técnica del entorno

Pega o resume tu matriz de comparación técnica. Analiza:

- funcionalidad;
- compatibilidad;
- costo;
- rendimiento;
- facilidad de uso.
## comparacion tecnica 
| Criterio         | Evaluación | Justificación                                                     |
| ---------------- | ---------- | ----------------------------------------------------------------- |
| Funcionalidad    | Excelente  | Permite programar, depurar y analizar datos en un mismo entorno.  |
| Compatibilidad   | Excelente  | Compatible con Python, Pandas, CSV y múltiples extensiones.       |
| Costo            | Excelente  | Es software gratuito y de código abierto.                         |
| Rendimiento      | Muy bueno  | Ejecuta proyectos de análisis de datos de forma rápida y estable. |
| Facilidad de uso | Muy buena  | Su interfaz es intuitiva y facilita el desarrollo.                |


Análisis

Funcionalidad: Visual Studio Code ofrece herramientas completas para programación, depuración y análisis de datos.

Compatibilidad: Funciona correctamente con Python y las librerías utilizadas durante el laboratorio.

Costo: No requiere licencias pagas, lo que facilita su adopción en entornos educativos.

Rendimiento: El procesamiento de archivos CSV con miles de registros se realizó sin inconvenientes.

Facilidad de uso: La integración de terminal, explorador y editor simplifica el trabajo del desarrollador.

---

## 8. Conclusión

Responde:

- ¿El entorno fue adecuado para trabajar con datos grandes?
- ¿Qué criterio fue más importante: funcionalidad, compatibilidad o costo?
- ¿Qué mejorarías del proceso?
- ¿Recomendarías este entorno para futuros proyectos? Justifica.

. Conclusión

¿El entorno fue adecuado para trabajar con datos grandes?

Sí. Visual Studio Code permitió procesar archivos CSV con miles de registros de manera eficiente, facilitando la exploración, análisis y generación de reportes.

¿Qué criterio fue más importante: funcionalidad, compatibilidad o costo?

La funcionalidad fue el criterio más importante, ya que permitió realizar todas las actividades del laboratorio dentro de una sola herramienta, incluyendo programación, depuración y ejecución de scripts.

¿Qué mejorarías del proceso?

Se podría automatizar la detección de errores y la validación de datos faltantes para reducir el tiempo de depuración y mejorar la calidad de los análisis.

¿Recomendarías este entorno para futuros proyectos? Justifica.

Sí. Visual Studio Code ofrece un excelente equilibrio entre funcionalidad, compatibilidad, rendimiento y costo. Además, cuenta con una amplia comunidad y extensiones que facilitan el desarrollo de proyectos relacionados con análisis de datos y programación en Python.

