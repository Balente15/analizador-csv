"""
📊 Analizador de CSV con Pandas
Autor: Luis (github.com/Balente15)

Analiza cualquier archivo CSV y genera un reporte con estadísticas,
valores nulos, tipos de datos y un resumen exportable.

Uso:
    python analizar.py archivo.csv
    python analizar.py ventas.csv --exportar

Requiere:
    pip install pandas tabulate
"""

import pandas as pd
import sys
import os
from tabulate import tabulate


def cargar_csv(ruta: str) -> pd.DataFrame:
    """Carga el archivo CSV y maneja errores comunes."""
    if not os.path.exists(ruta):
        print(f"❌ Archivo no encontrado: {ruta}")
        sys.exit(1)

    try:
        df = pd.read_csv(ruta)
        print(f"✅ Archivo cargado: {ruta}")
        return df
    except Exception as e:
        print(f"❌ Error al leer el archivo: {e}")
        sys.exit(1)


def resumen_general(df: pd.DataFrame):
    """Imprime un resumen general del dataset."""
    print("\n" + "=" * 50)
    print("  📋 RESUMEN GENERAL")
    print("=" * 50)
    print(f"  📌 Filas:         {df.shape[0]:,}")
    print(f"  📌 Columnas:      {df.shape[1]}")
    print(f"  📌 Celdas totales:{df.shape[0] * df.shape[1]:,}")
    print(f"  📌 Memoria:       {df.memory_usage(deep=True).sum() / 1024:.1f} KB")
    print("=" * 50)


def analizar_columnas(df: pd.DataFrame):
    """Analiza cada columna: tipo, nulos, únicos."""
    print("\n  📊 ANÁLISIS DE COLUMNAS")
    print("-" * 50)

    info = []
    for col in df.columns:
        nulos = df[col].isnull().sum()
        pct_nulos = (nulos / len(df)) * 100
        unicos = df[col].nunique()
        tipo = str(df[col].dtype)
        info.append([col, tipo, unicos, nulos, f"{pct_nulos:.1f}%"])

    headers = ["Columna", "Tipo", "Únicos", "Nulos", "% Nulos"]
    print(tabulate(info, headers=headers, tablefmt="rounded_outline"))


def estadisticas_numericas(df: pd.DataFrame):
    """Estadísticas descriptivas de columnas numéricas."""
    numericas = df.select_dtypes(include="number")
    if numericas.empty:
        print("\n  ℹ️  No se encontraron columnas numéricas.")
        return

    print("\n  📈 ESTADÍSTICAS NUMÉRICAS")
    print("-" * 50)
    stats = numericas.describe().round(2)
    print(tabulate(stats, headers="keys", tablefmt="rounded_outline"))


def top_valores(df: pd.DataFrame):
    """Muestra los valores más frecuentes en columnas de texto."""
    categoricas = df.select_dtypes(include="object")
    if categoricas.empty:
        return

    print("\n  🔝 TOP 3 VALORES POR COLUMNA (texto)")
    print("-" * 50)

    for col in categoricas.columns[:5]:  # Máximo 5 columnas
        top = df[col].value_counts().head(3)
        print(f"\n  [{col}]")
        for val, cnt in top.items():
            pct = (cnt / len(df)) * 100
            print(f"    • {val}: {cnt} ({pct:.1f}%)")


def exportar_reporte(df: pd.DataFrame, ruta_original: str):
    """Exporta un reporte de estadísticas a CSV."""
    nombre = os.path.splitext(ruta_original)[0] + "_reporte.csv"
    df.describe(include="all").round(2).to_csv(nombre)
    print(f"\n  💾 Reporte exportado: {nombre}")


def main():
    if len(sys.argv) < 2:
        print("Uso: python analizar.py <archivo.csv> [--exportar]")
        print("Ejemplo: python analizar.py ventas.csv")
        sys.exit(1)

    ruta = sys.argv[1]
    exportar = "--exportar" in sys.argv

    print("\n🔍 Analizando archivo...")
    df = cargar_csv(ruta)
    resumen_general(df)
    analizar_columnas(df)
    estadisticas_numericas(df)
    top_valores(df)

    if exportar:
        exportar_reporte(df, ruta)

    print("\n✅ Análisis completado.\n")


if __name__ == "__main__":
    main()
