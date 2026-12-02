# Rita Rocha nª19 12A feito no âmbito da disciplina de AIB

import math

# Pedir o raio ao utilizador
raio = float(input("Introduza o raio do círculo: "))

# Calcular a área e o perímetro
area = math.pi * (raio ** 2)
perimetro = 2 * math.pi * raio

# Apresentar os resultados
print("--- Resultados do Módulo Math ---")
print("Área do Círculo:", round(area, 3))
print("Perímetro da Circunferência:", round(perimetro, 3))