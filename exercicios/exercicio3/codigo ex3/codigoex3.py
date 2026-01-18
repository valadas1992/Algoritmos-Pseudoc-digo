
valor_inicial = int(input("Digite o valor inicial: "))
valor_final = int(input("Digite o valor final: "))

soma = 0
contador = 0

for i in range(valor_inicial, valor_final + 1):
    soma += i
    contador += 1

media = soma / contador

print("A média dos valores é:", media)