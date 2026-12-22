from  fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import joblib
from pydantic import BaseModel

app=FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_headers=["*"],
    allow_methods=["*"],
)
modelo=joblib.load("modelo_casas.joblib")

class Casas(BaseModel):
    tamanho_m2: float
    quartos: int


@app.post("/prever")
def previsao(casa:Casas):
    nova_casa=pd.DataFrame([[casa.tamanho_m2,casa.quartos]],columns=['tamanho_m2','quartos'])
    previsao_casas=modelo.predict(nova_casa)
    return {"preco_estimado_mil":round(float(previsao_casas[0]),2)}

