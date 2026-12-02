# Pedir o valor do levantamento
valor = int(input("Qual o valor que pretende levantar? "))

# Validar o valor introduzido
if valor < 10 or valor > 400 or valor % 5 != 0:
    print("Valor inválido. O levantamento deve ser entre 10€ e 400€ e múltiplo de 5.")
else:
    # Calcular as notas de cada valor, por ordem decrescente
    nota_200 = valor // 200
    valor = valor % 200

    nota_100 = valor // 100
    valor = valor % 100

    nota_50 = valor // 50
    valor = valor % 50

    nota_20 = valor // 20
    valor = valor % 20

    nota_10 = valor // 10
    valor = valor % 10

    nota_5 = valor // 5
    valor = valor % 5

    # Apresentar as notas utilizadas
    if nota_200 > 0:
        print(f"{nota_200} nota(s) de 200€")
    if nota_100 > 0:
        print(f"{nota_100} nota(s) de 100€")
    if nota_50 > 0:
        print(f"{nota_50} nota(s) de 50€")
    if nota_20 > 0:
        print(f"{nota_20} nota(s) de 20€")
    if nota_10 > 0:
        print(f"{nota_10} nota(s) de 10€")
    if nota_5 > 0:
        print(f"{nota_5} nota(s) de 5€")