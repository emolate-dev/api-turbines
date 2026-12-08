from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class DatosTurbina(BaseModel):
    turbina_id: str
    temperatura: float
    vibracion: float

@app.post("/predecir-falla")
def evaluar_turbina(datos: DatosTurbina):
    riesgo = 0.85 if datos.temperatura > 75.0 else 0.12
    estado = "CRÍTICO" if riesgo > 0.7 else "NORMAL"

    return {
        "turbina": datos.turbina_id,
        "probabilidad_falla": riesgo,
        "diagnostico": estado
    }
