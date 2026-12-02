#Feito por Rita Rocha Nº19, 12ºA, no âmbito da disciplina AIB
import random

numero = random.randint(0, 100)
tentativas = 0

while True:
    resposta = int(input("Adivinhe o número entre 0 e 100: "))
    tentativas += 1

    if resposta == numero:
        print("Acertou!!")
        print("Número de tentativas:", tentativas)
        break

    elif resposta < numero:
        print("Mais Alto!")

    else:
        print("Mais Baixo!")