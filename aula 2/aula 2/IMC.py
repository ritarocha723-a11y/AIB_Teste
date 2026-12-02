# Rita Rocha nª19 12A feito no âmbito da disciplina de AIB

def calcular_imc(peso, altura):
    imc = peso / (altura ** 2)
    imc_arredondado = round(imc, 2)

    if imc_arredondado < 18.5:
        categoria = "Baixo peso"
    elif imc_arredondado < 25.0:
        categoria = "Peso normal"
    elif imc_arredondado < 30.0:
        categoria = "Excesso de peso"
    else:
        categoria = "Obesidade"

    return f"IMC: {imc_arredondado} - {categoria}"


# Pedir dados ao utilizador
peso = float(input("Introduza o seu peso em kg: "))
altura = float(input("Introduza a sua altura em metros: "))

# Calcular e apresentar o resultado
print(calcular_imc(peso, altura))