#!/usr/bin/env python3
"""
generate_data.py — Genera sales_data.csv con datos SINTÉTICOS
(inventados con una semilla fija, no provienen de ninguna empresa real)
para poder demostrar el flujo de análisis de datos de principio a fin.
"""

import csv
import random
from datetime import date, timedelta

random.seed(42)

PRODUCTS = [
    ("Laptop Pro 14", "Electrónica", 950.0),
    ("Mouse Inalámbrico", "Electrónica", 18.5),
    ("Silla Ergonómica", "Oficina", 220.0),
    ("Monitor 27''", "Electrónica", 310.0),
    ("Escritorio Ajustable", "Oficina", 380.0),
    ("Teclado Mecánico", "Electrónica", 75.0),
    ("Lámpara LED", "Oficina", 25.0),
    ("Audífonos Bluetooth", "Electrónica", 60.0),
]

REGIONS = ["Quito", "Guayaquil", "Cuenca", "Ambato"]


def generate_rows(n_days=180):
    rows = []
    start = date(2026, 1, 1)
    order_id = 1000

    for day_offset in range(n_days):
        current_date = start + timedelta(days=day_offset)
        # entre 3 y 12 ventas por día, con más actividad en fin de semana
        n_sales = random.randint(3, 8)
        if current_date.weekday() >= 5:
            n_sales += random.randint(2, 6)

        for _ in range(n_sales):
            product, category, base_price = random.choice(PRODUCTS)
            quantity = random.choices([1, 2, 3, 4], weights=[60, 25, 10, 5])[0]
            # pequeña variación de precio (descuentos ocasionales)
            price = round(base_price * random.uniform(0.9, 1.05), 2)
            region = random.choice(REGIONS)

            rows.append({
                "order_id": order_id,
                "date": current_date.isoformat(),
                "product": product,
                "category": category,
                "region": region,
                "quantity": quantity,
                "unit_price": price,
                "total": round(price * quantity, 2),
            })
            order_id += 1

    return rows


def main():
    rows = generate_rows()
    with open("sales_data.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    print(f"Generado sales_data.csv con {len(rows)} registros (datos sintéticos, semilla fija=42).")


if __name__ == "__main__":
    main()
