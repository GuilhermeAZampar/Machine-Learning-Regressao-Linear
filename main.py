import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import train_test_split as tts
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error as mae

df=pd.read_csv('casas.csv')

X=df[['tamanho_m2','quartos']]
Y=df['preco_mil']
X_train,X_test,y_train,y_test=tts(X,Y,test_size=0.2,random_state=42)
modelo=LinearRegression()
modelo.fit(X_train,y_train)
previsoes=modelo.predict(X_test)
erro = mae(y_test,previsoes)
print("Previsoes valores das casas: ", np.array2string(previsoes,precision=2,separator=','))
print("Valores Reais: ", np.array2string(y_test.values,precision=2,separator=','))
print(f"Erro do modelo em reais(mil): {erro:.2f}")


casa_nova=pd.DataFrame([[150,3]],columns=['tamanho_m2','quartos'])
preco_estimado=modelo.predict(casa_nova)
print(f"Valor estimado casa nova: {preco_estimado[0]:.2f} mil")

print("Coeficiente (Variação p/ unidade):", np.array2string(modelo.coef_,precision=2,separator=','))
print(f"Base de valor : {modelo.intercept_:.2f}")

joblib.dump(modelo,'modelo_casas.joblib')
print("Modelo salvo com sucesso")