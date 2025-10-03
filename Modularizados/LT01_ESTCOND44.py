'''
Receba o número da base e do expoente. Calcule e mostre o valor da 
potência.
'''

def calcular_potencia(base, expoente):
    # indice variáveis
    resultado = 1
    contador = 1

    # Loop para calcular potência
    while contador <= expoente:
        resultado *= base
        contador += 1

    return resultado

# Entrada de dados
base = int(input("Digite a base: "))
expoente = int(input("Digite o expoente: "))

# Chamada da função
resultado = calcular_potencia(base, expoente)

# Saída
print(f"{base} elevado a {expoente} é {resultado}")
