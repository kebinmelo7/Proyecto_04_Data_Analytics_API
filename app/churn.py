from functools import lru_cache
from pathlib import Path

import joblib
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "modelo_churn.pkl"


@lru_cache(maxsize=1)
def cargar_modelo():
    """
    Carga el modelo entrenado una sola vez y lo mantiene en memoria,
    para que las siguientes peticiones no vuelvan a leer el archivo
    desde disco cada vez.
    """
    return joblib.load(MODEL_PATH)


def predecir_churn(datos_cliente: dict) -> dict:
    modelo = cargar_modelo()

    df_cliente = pd.DataFrame([datos_cliente])

    prediccion = modelo.predict(df_cliente)[0]
    probabilidad = float(modelo.predict_proba(df_cliente)[0][1])

    if probabilidad >= 0.6:
        nivel = "Alto"
    elif probabilidad >= 0.3:
        nivel = "Medio"
    else:
        nivel = "Bajo"

    return {
        "churn_predicho": "Si" if prediccion == 1 else "No",
        "probabilidad_churn": round(probabilidad, 4),
        "nivel_riesgo": nivel,
    }