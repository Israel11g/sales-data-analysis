# 📊 Sales Data Analysis

Análisis exploratorio de datos de ventas con **pandas** y **matplotlib**: ingresos por mes, por categoría y ranking de productos.

> ℹ️ **Nota sobre los datos:** `sales_data.csv` se genera con `generate_data.py` usando una semilla fija (datos **sintéticos**, no de una empresa real). Esto permite reproducir el análisis exactamente igual en cualquier máquina. Para usar datos reales, basta con reemplazar el CSV manteniendo las mismas columnas.

## 🧰 Stack

- Python 3.8+
- pandas
- matplotlib

## 🚀 Cómo correrlo

```bash
pip install -r requirements.txt
python3 generate_data.py   # genera sales_data.csv (1200+ registros sintéticos)
python3 analysis.py        # imprime el resumen y guarda los gráficos en charts/
```

## 📈 Qué produce

**En consola:**
- Rango de fechas, total de órdenes, ingresos totales y ticket promedio
- Ingresos agrupados por categoría y por región
- Top 5 productos por ingresos

**En `charts/`:**
- `ingresos_mensuales.png`
- `ingresos_por_categoria.png`
- `top_productos.png`

## 📁 Estructura

```
data-analysis-project/
├── generate_data.py
├── analysis.py
├── requirements.txt
├── sales_data.csv      (generado, no versionar si usas datos reales/sensibles)
└── charts/              (generado)
```

## 🗺️ Próximos pasos

- Convertir el script en un notebook Jupyter con celdas explicativas
- Agregar un modelo simple de forecasting (ej. regresión o Prophet) sobre ingresos mensuales
- Publicar un dashboard interactivo con Streamlit
