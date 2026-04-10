

import requests
import pandas as pd
from src.config import CIUDADES, DAYS_BACK


def extraer_ciudad(nombre_ciudad, latitud, longitud):
    URL = f"https://api.open-meteo.com/v1/forecast?latitude={latitud}&longitude={longitud}&daily=temperature_2m_max,temperature_2m_min,precipitation_sum&past_days={DAYS_BACK}&forecast_days=0"

    try:
        response = requests.get(URL)
        if response.status_code == 200:
            data = response.json()
            df = pd.DataFrame(data["daily"])
            df["ciudad"] = nombre_ciudad
            return df
    except Exception as e:
        print(f"Error descargando {nombre_ciudad}: {e}")
        return None


def extraer_todo():
    listas = []
    for nombre_ciudad, coordenadas in CIUDADES.items():
        df = extraer_ciudad(
            nombre_ciudad, coordenadas["lat"], coordenadas["lon"])
        if df is not None:
            listas.append(df)
    df = pd.concat(listas)

    return df
