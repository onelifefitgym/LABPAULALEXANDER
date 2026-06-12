from pathlib import Path

# Carpeta raíz del proyecto
BASE_DIR = Path(__file__).resolve().parent.parent

# Archivo principal limpio
PARQUET_FILE = BASE_DIR / "03_Dataclean" / "XAUUSD_M1_clean.parquet"