# Rita Rocha nª19 12A feito no âmbito da disciplina de AIB

def area_perimetro_retangulo(largura, altura):
    area = largura * altura
    perimetro = 2 * (largura + altura)

    return area, perimetro


# Pedir as dimensões ao utilizador
l = float(input("Introduza a largura do retângulo: "))
alt = float(input("Introduza a altura do retângulo: "))

# Chamar a função e desempacotar os resultados
a, p = area_perimetro_retangulo(l, alt)

# Apresentar os resultados
print("--- Resultados ---")
print("Área do Retângulo:", a)
print("Perímetro do Retângulo:", p)