'''Receba um número N. Calcule e mostre a série 1 + 1/1! + 1/2! + ... + 1/N!
'''
# Declaração Varáveis
Num = int(input("Digite um número inteiro N: "))

# Indice variáveis
soma = 1  
fatorial = 1
contador = 1

# calcular 1/1! + 1/2! + ... + 1/N!
while contador <= Num:
    fatorial *= contador   # calcula o fatorial
    soma += 1 / fatorial  #incrimenta 1
    contador += 1

# Saída
print(f"A soma da série 1 + 1/1! + ... + 1/{Num}! é {soma:.6f}")
