import sys
from pathlib import Path
import pandas as pd

# Agregar carpeta de configuración
sys.path.append(str(Path(__file__).resolve().parent.parent / "00_Config"))

from config import PARQUET_FILE

df = pd.read_parquet(PARQUET_FILE)

print(df.head())
print("\nFilas:", len(df))
print("\nColumnas:")
print(df.columns.tolist())