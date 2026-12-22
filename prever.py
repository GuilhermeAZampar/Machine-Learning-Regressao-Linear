import pandas as pd
import joblib

modelo=joblib.load('modelo_casas.joblib')
df=pd.DataFrame([[270,10]],columns=['tamanho_m2','quartos'])
previsao=modelo.predict(df)
print(f"Previsao: {previsao[0]:.2f}")
