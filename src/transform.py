import pandas as pd


def transformacion(df: pd.DataFrame):
    df.rename(columns={"time": "date"}, inplace=True)
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values(by=["ciudad", "date"])
    df["temp_rango"] = df["temperature_2m_max"] - df["temperature_2m_min"]
    df = df.dropna(subset="temp_rango")
    return df
