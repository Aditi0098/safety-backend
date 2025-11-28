from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class SOS(BaseModel):
    latitude: float
    longitude: float

sos_alerts: List[SOS] = []

@app.post("/sos")
def receive_sos(sos: SOS):
    sos_alerts.append(sos)
    print("🚨 SOS RECEIVED:", sos)
    return {"status": "success", "message": "SOS received"}

@app.get("/alerts")
def get_alerts():
    return sos_alerts

