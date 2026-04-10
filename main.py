
from src.extract import extraer_todo
from src.transform import transformacion
from src.load import cargar_pipeline


def ejecutar_pipeline():
    data_extraida = extraer_todo()
    data_transformada = transformacion(data_extraida)
    cargar_pipeline(data_transformada)


if __name__ == "__main__":
    ejecutar_pipeline()
