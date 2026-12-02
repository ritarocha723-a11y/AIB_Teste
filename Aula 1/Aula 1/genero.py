# Pedir uma letra ao utilizador
letra = input("Introduza uma letra (F/M): ")

# Normalizar a letra para maiúscula
letra = letra.upper()

# Verificar o género
if letra == "F":
    print("F - Feminino")
elif letra == "M":
    print("M - Masculino")
else:
    print("Género Inválido")