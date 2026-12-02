# Pedir uma palavra ou frase ao utilizador
frase = input("Introduza uma palavra ou frase: ")

# Inicializar os contadores das vogais
a = 0
e = 0
i = 0
o = 0
u = 0

# Percorrer cada letra da frase
for letra in frase.upper():
    if letra == "A":
        a += 1
    elif letra == "E":
        e += 1
    elif letra == "I":
        i += 1
    elif letra == "O":
        o += 1
    elif letra == "U":
        u += 1

# Apresentar os resultados
print(f"A - {a}; E - {e}; I - {i}; O - {o}; U - {u}")