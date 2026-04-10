import duckdb
from src.config import DB_PATH


def cargar_pipeline(df):
    conn = duckdb.connect(DB_PATH)
    conn.execute("CREATE OR REPLACE TABLE clima_diario AS SELECT * FROM df")
    conn.close()
    print(f"Datos cargados en {DB_PATH}")
