# model.py
from sklearn.linear_model import LinearRegression
import numpy as np

def treinar_modelo():
    x = np.array([1, 2, 3, 4, 5]).reshape(-1, 1)
    y = np.array([2, 4, 6, 8, 10])

    modelo = LinearRegression()
    modelo.fit(x, y)
    return modelo

def prever(modelo, valor):
    return modelo.predict([[valor]])[0]
