'''Receba 100 números inteiros reais. Verifique e mostre o maior e o menor
valor. Obs.: somente valores positivos.'''
# Indice
contador = 1

# Recebe o primeiro número positivo para inicializar maior e menor
while True:
    numero = float(input(f"Digite o {contador}º número positivo: "))
    if numero > 0:
        maior = numero
        menor = numero
        contador += 1
        break
    else:
        print("Apenas valores positivos são aceitos.")

# Recebe os outros 99 números
while contador <= 100:
    numero = float(input(f"Digite o {contador} número positivo: "))
    if numero > 0:
        if numero > maior:
            maior = numero
        if numero < menor:
            menor = numero
        contador += 1
    else:
        print("Apenas valores positivos são aceitos.")

# Saída
print(f"O maior valor informado foi: {maior}")
print(f"O menor valor informado foi: {menor}")
