# Pedir os três lados ao utilizador
a = float(input("Introduza o primeiro lado: "))
b = float(input("Introduza o segundo lado: "))
c = float(input("Introduza o terceiro lado: "))

# Validar se os lados formam um triângulo
if a + b > c and a + c > b and b + c > a:
    # Classificar o triângulo
    if a == b and b == c:
        print("Valores formam um triângulo Equilátero")
    elif a == b or a == c or b == c:
        print("Valores formam um triângulo Isósceles")
    else:
        print("Valores formam um triângulo Escaleno")
else:
    print("Não formam triângulo")