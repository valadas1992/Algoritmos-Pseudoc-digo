soma = 0
contador = 0

numero = int(input("Introduza um número: "))

while numero >= 0:
    if numero % 2 == 0:
        soma += numero
        contador += 1
    numero = int(input("Introduza um número: "))

if contador > 0:
    media = soma / contador
    print("A média dos números pares é:", media)
else:
    print("Nenhum número par foi introduzido.")