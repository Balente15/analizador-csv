# 📊 Analizador de CSV con Pandas

Herramienta CLI que analiza cualquier archivo CSV y genera estadísticas detalladas: tipos de datos, valores nulos, distribuciones y más.

## 📸 Demo

```
$ python analizar.py datos_ejemplo.csv

🔍 Analizando archivo...
✅ Archivo cargado: datos_ejemplo.csv

==================================================
  📋 RESUMEN GENERAL
==================================================
  📌 Filas:          15
  📌 Columnas:       6
  📌 Celdas totales: 90
  📌 Memoria:        8.2 KB
==================================================

  📊 ANÁLISIS DE COLUMNAS
  ╭───────────┬──────────┬────────┬───────┬─────────╮
  │ Columna   │ Tipo     │ Únicos │ Nulos │ % Nulos │
  ├───────────┼──────────┼────────┼───────┼─────────┤
  │ producto  │ object   │     15 │     0 │    0.0% │
  │ precio    │ int64    │     14 │     0 │    0.0% │
  │ cantidad  │ int64    │     13 │     0 │    0.0% │
  ╰───────────┴──────────┴────────┴───────┴─────────╯
```

## ⚙️ Instalación

```bash
git clone https://github.com/Balente15/analizador-csv
cd analizador-csv
pip install pandas tabulate
```

## 🚀 Uso

```bash
# Análisis básico
python analizar.py tu_archivo.csv

# Análisis + exportar reporte
python analizar.py tu_archivo.csv --exportar
```

## 🛠️ Tecnologías

- Python 3.x
- `pandas` — análisis y manipulación de datos
- `tabulate` — tablas bonitas en terminal

## 👤 Autor

Luis — [github.com/Balente15](https://github.com/Balente15)
