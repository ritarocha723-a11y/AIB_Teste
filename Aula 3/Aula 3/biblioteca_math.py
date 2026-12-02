# Feito por Rita Rocha nº19 12ºA no âmbito da disciplina AIB
import math

# Pedir o valor do raio
R = float(input("Introduza o valor do raio: "))

# Calcular o perímetro da circunferência
P = 2 * math.pi * R

# Calcular a área do círculo
A = math.pi * R**2

# Calcular o volume da esfera
V = (4 * math.pi * R**3) / 3

# Apresentar os resultados
print("Perímetro da circunferência:", P)
print("Área do círculo:", A)
print("Volume da esfera:", V)