'''
Receba um número. Calcule e mostre a série 1 + 1/2 + 1/3 + ... + 1/N
'''

# Função que calcula a soma da série
def calcular_serie(num):
    soma = 0
    contador = 1
    # somar a série
    while contador <= num:
        soma += 1 / contador
        contador += 1
    return soma

# Declaração Variáveis
Num = int(input("Digite um número inteiro N: "))

# Chamada da função
resultado = calcular_serie(Num)

# Saída
print(f"A soma da série 1 + 1/2 + ... + 1/{Num} é {resultado:.4f}")
