# Rita Rocha nª19 12A feito no âmbito da disciplina de AIB

import random

# PARTE A - Tupla de alunos

# Criar uma tupla com 8 alunos
alunos = ("Ana", "Bruno", "Carlos", "Diana",
          "Eduardo", "Fernanda", "Gustavo", "Helena")

# Pedir o número do aluno ao utilizador
numero = int(input("Introduza um número de aluno (1 a 8): "))

# Apresentar o aluno correspondente
print("Alun@ correspondente ao nº", numero, ":", alunos[numero - 1])

# Apresentar os resultados do fatiamento e ordenação
print("--- Fatiamento e Ordenação ---")

print("Os 3 primeiros alunos:", alunos[0:3])

print("Os últimos 4 alunos:", alunos[-4:])

print("Lista Ordenada:", sorted(alunos))


# PARTE B - Números aleatórios

# Criar uma tupla com 5 números aleatórios
numeros = (
    random.randint(1, 100),
    random.randint(1, 100),
    random.randint(1, 100),
    random.randint(1, 100),
    random.randint(1, 100)
)

# Apresentar os resultados
print("--- Números Aleatórios ---")

print("Tupla gerada:", numeros)

print("Maior número:", max(numeros))

print("Menor número:", min(numeros))