'''
Receba 2 números inteiros, verifique qual o maior entre eles. Calcule e 
mostre o resultado da somatória dos números ímpares entre esses valores.
'''

# Função que calcula a soma dos números ímpares entre dois valores
def somar_impares(num1, num2):
    # Validação maior e menor
    if num1 > num2:
        maior = num1
        menor = num2
    else:
        maior = num2
        menor = num1

    # soma
    soma_impares = 0
    contador = menor

    # somar os ímpares
    while contador <= maior:
        if contador % 2 != 0:  # verifica se é ímpar
            soma_impares += contador
        contador += 1

    return soma_impares, menor, maior

# Declaração Variáveis
num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))

# Chamada da função
soma, menor, maior = somar_impares(num1, num2)

# Saída
print(f"A soma dos números ímpares entre {menor} e {maior} é {soma}")
