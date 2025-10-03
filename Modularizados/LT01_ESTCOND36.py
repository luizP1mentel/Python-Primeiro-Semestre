'''
Receba um número N. Calcule e mostre a série 1 + 1/1! + 1/2! + ... + 1/N!
'''

# Função que calcula a série
def calcular_serie(N):
    # Indice variáveis
    soma = 1  
    fatorial = 1
    contador = 1

    # calcular 1/1! + 1/2! + ... + 1/N!
    while contador <= N:
        fatorial *= contador   # calcula o fatorial
        soma += 1 / fatorial  # incrementa 1
        contador += 1

    return soma

# Declaração Variáveis
Num = int(input("Digite um número inteiro N: "))

# Chamada da função
soma = calcular_serie(Num)

# Saída
print(f"A soma da série 1 + 1/1! + ... + 1/{Num}! é {soma:.6f}")
