'''
Calcule e mostre a série 1 + 2/3 + 3/5 + ... + 50/99
'''

def soma_serie():
    # Declaração Variáveis
    numerador = 1
    denominador = 1
    soma = 0

    # Loop até numerador = 50
    while numerador <= 50:
        soma += numerador / denominador
        numerador += 1
        denominador += 2

    return soma

# Saída
resultado = soma_serie()
print(f"A soma da série é: {resultado:.4f}")
