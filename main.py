from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
import os

app = FastAPI(
    title="Auto Tech Pro AI API",
    description="Backend de asistencia técnica automotriz impulsado por IA",
    version="1.0.0"
)

class ConsultaVehiculo(BaseModel):
    marca: str
    modelo: str
    anio: int
    sintomas: str

@app.get("/")
def read_root():
    return {
        "mensaje": "Bienvenido al backend de Auto Tech Pro AI",
        "estado": "Activo"
    }

@app.post("/analizar")
def analizar_problema(consulta: ConsultaVehiculo):
    return {
        "status": "success",
        "vehiculo": {
            "marca": consulta.marca,
            "modelo": consulta.modelo,
            "anio": consulta.anio
        },
        "diagnostico_estimado": "[Simulación] Sugerimos revisar el sistema de inyección de combustible y escanear códigos OBD-II."
    }

if __name__ == "__main__":
    # Koyeb asigna dinámicamente el puerto mediante la variable de entorno PORT
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)