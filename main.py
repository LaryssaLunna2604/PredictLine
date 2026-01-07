# main.py
from model import treinar_modelo, prever

modelo = treinar_modelo()

valor = float(input("Digite um valor para previsão: "))
resultado = prever(modelo, valor)

print(f"Previsão para {valor}: {resultado:.2f}")
