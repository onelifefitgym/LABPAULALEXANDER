import sys
from pathlib import Path
import pandas as pd

sys.path.append(str(Path(__file__).resolve().parent.parent / "00_Config"))
from config import PARQUET_FILE

df = pd.read_parquet(PARQUET_FILE)

# El índice ya es DatetimeIndex con timezone UTC
# dayofweek ya está precalculado: 0 = lunes
mondays = df[df["dayofweek"] == 0].copy()
mondays["date"] = mondays.index.date

# Rango diario por lunes: max(High) - min(Low)
daily = mondays.groupby("date").agg(
    Open=("Open", "first"),
    High=("High", "max"),
    Low=("Low", "min"),
    Close=("Close", "last"),
    candles=("Close", "count"),
)
daily["range"] = daily["High"] - daily["Low"]
daily = daily.sort_index()

# Resultados
print(f"Total de lunes: {len(daily)}\n")
print(daily[["Open", "High", "Low", "Close", "range", "candles"]].to_string())

print("\n--- Estadísticas del rango diario (USD) ---")
print(daily["range"].describe().round(2))

print(f"\nLunes con mayor rango: {daily['range'].idxmax()}  →  {daily['range'].max():.2f}")
print(f"Lunes con menor rango: {daily['range'].idxmin()}  →  {daily['range'].min():.2f}")
