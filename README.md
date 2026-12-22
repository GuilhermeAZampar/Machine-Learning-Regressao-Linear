Previsão de Preço de Casas com Machine Learning
Desenvolvi este projeto para estimar o preço de imóveis a partir da metragem (m²) e do número de quartos, integrando um modelo de Regressão Linear Múltipla treinado em Python (pandas, numpy, scikit-learn e joblib) a uma API REST em FastAPI e uma interface em React (Vite).

Para executar localmente, clone o repositório:


git clone https://github.com/GuilhermeAZampar/Machine-Learning-Regressao-Linear.git
cd Machine-Learning-Regressao-Linear

# Back-end
pip install fastapi uvicorn pandas numpy scikit-learn joblib
uvicorn api:app --reload

# Front-end (em outro terminal)
cd frontend
npm install
npm run dev

#
Desenvolvido por Guilherme Zampar.
