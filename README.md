# Pipeline Climático con Airflow

Pipeline de datos que extrae información climática diaria de ciudades chilenas usando la API de Open-Meteo, aplica transformaciones y carga los resultados en una base de datos DuckDB. El pipeline es orquestado automáticamente con Apache Airflow.

## Tecnologías

- **Python** — lenguaje principal
- **Apache Airflow** — orquestación y scheduling del pipeline
- **Pandas** — transformación de datos
- **DuckDB** — base de datos analítica local
- **Open-Meteo API** — fuente de datos climáticos (sin API key)

## Arquitectura

```
Extract → Transform → Load
   ↑
Airflow DAG (diario, 08:00)
```

```
weather-pipeline/
├── dags/
│   └── weather_dag.py      # DAG de Airflow
├── src/
│   ├── config.py           # Ciudades y parámetros
│   ├── extract.py          # Llamada a la API
│   ├── transform.py        # Limpieza y cálculos
│   └── load.py             # Carga a DuckDB
├── data/                   # Base de datos generada (ignorada en git)
├── main.py                 # Ejecución manual del pipeline
└── requirements.txt
```

## Ciudades monitoreadas

| Ciudad | Latitud | Longitud |
|---|---|---|
| Santiago | -33.45 | -70.67 |
| Valparaíso | -33.05 | -71.63 |
| Concepción | -36.82 | -73.05 |

## Variables extraídas

- `temperature_2m_max` — temperatura máxima diaria (°C)
- `temperature_2m_min` — temperatura mínima diaria (°C)
- `precipitation_sum` — precipitación acumulada diaria (mm)
- `temp_rango` — amplitud térmica calculada (máx - mín)

## Cómo ejecutar

### Instalación

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Ejecución manual

```bash
python main.py
```

### Con Airflow

```bash
PYTHONPATH="/ruta/al/proyecto/weather-pipeline" airflow standalone
```

Acceder a `http://localhost:8080`, activar el DAG `weather_pipeline` y ejecutarlo.

## Aprendizajes

- Integración con APIs REST sin autenticación
- Orquestación de pipelines con Apache Airflow (DAGs, scheduling, PythonOperator)
- Patrón ETL modular con separación por capas
- Uso de DuckDB como base de datos analítica local
