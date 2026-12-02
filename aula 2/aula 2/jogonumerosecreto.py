# Rita Rocha nª19 12A feito no âmbito da disciplina de AIB
import random

# Função para verificar o palpite
def verificar_palpite(numero_secreto, palpite):
    if palpite > numero_secreto:
        return "Menor"
    elif palpite < numero_secreto:
        return "Maior"
    else:
        return "Acertou"


# Gerar um número secreto entre 1 e 50
numero_secreto = random.randint(1, 50)

# Inicializar o palpite
palpite = 0

# Continuar a pedir números até acertar
while palpite != numero_secreto:
    palpite = int(input("Adivinhe o número secreto (1 a 50): "))

    resultado = verificar_palpite(numero_secreto, palpite)

    print(resultado)

print("Parabéns! Acertaste no número secreto!")