#!/usr/bin/env python3
"""
analysis.py — Análisis exploratorio de sales_data.csv con pandas,
genera métricas clave y guarda 3 gráficos en la carpeta charts/.

Uso:
    python3 generate_data.py   # genera sales_data.csv si no existe
    python3 analysis.py
"""

import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # no requiere entorno gráfico
import matplotlib.pyplot as plt

CSV_PATH = "sales_data.csv"
CHARTS_DIR = "charts"


def load_data() -> pd.DataFrame:
    df = pd.read_csv(CSV_PATH, parse_dates=["date"])
    df["month"] = df["date"].dt.to_period("M").astype(str)
    return df


def print_summary(df: pd.DataFrame):
    print("=" * 60)
    print("RESUMEN GENERAL")
    print("=" * 60)
    print(f"Periodo:            {df['date'].min().date()} → {df['date'].max().date()}")
    print(f"Total de órdenes:   {len(df)}")
    print(f"Ingresos totales:   ${df['total'].sum():,.2f}")
    print(f"Ticket promedio:    ${df['total'].mean():.2f}")

    print("\nIngresos por categoría:")
    print(df.groupby("category")["total"].sum().sort_values(ascending=False).to_string())

    print("\nTop 5 productos por ingresos:")
    print(df.groupby("product")["total"].sum().sort_values(ascending=False).head(5).to_string())

    print("\nIngresos por región:")
    print(df.groupby("region")["total"].sum().sort_values(ascending=False).to_string())


def make_charts(df: pd.DataFrame):
    os.makedirs(CHARTS_DIR, exist_ok=True)

    # 1. Ingresos mensuales
    monthly = df.groupby("month")["total"].sum()
    plt.figure(figsize=(9, 5))
    monthly.plot(kind="bar", color="#2563eb")
    plt.title("Ingresos mensuales")
    plt.ylabel("Ingresos (USD)")
    plt.xlabel("Mes")
    plt.tight_layout()
    plt.savefig(f"{CHARTS_DIR}/ingresos_mensuales.png", dpi=120)
    plt.close()

    # 2. Ingresos por categoría
    by_category = df.groupby("category")["total"].sum().sort_values(ascending=False)
    plt.figure(figsize=(7, 5))
    by_category.plot(kind="bar", color="#16a34a")
    plt.title("Ingresos por categoría")
    plt.ylabel("Ingresos (USD)")
    plt.xlabel("Categoría")
    plt.tight_layout()
    plt.savefig(f"{CHARTS_DIR}/ingresos_por_categoria.png", dpi=120)
    plt.close()

    # 3. Top 5 productos
    top_products = df.groupby("product")["total"].sum().sort_values(ascending=False).head(5)
    plt.figure(figsize=(8, 5))
    top_products.plot(kind="barh", color="#d97706")
    plt.title("Top 5 productos por ingresos")
    plt.xlabel("Ingresos (USD)")
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig(f"{CHARTS_DIR}/top_productos.png", dpi=120)
    plt.close()

    print(f"\nGráficos guardados en ./{CHARTS_DIR}/")


def main():
    if not os.path.exists(CSV_PATH):
        print(f"[!] No se encontró {CSV_PATH}. Ejecuta primero: python3 generate_data.py")
        return

    df = load_data()
    print_summary(df)
    make_charts(df)


if __name__ == "__main__":
    main()
