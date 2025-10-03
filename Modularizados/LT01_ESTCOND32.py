'''
Receba um número inteiro. Calcule e mostre o seu fatorial.
'''

# Função que calcula o fatorial
def calcular_fatorial(numero):
    fatorial = 1
    contador = 1
    # Calcular fatorial
    while contador <= numero:
        fatorial = fatorial * contador
        contador += 1
    return fatorial

# Declaração Variáveis
numero = int(input("Digite um número inteiro: "))

# Chamada da função
resultado = calcular_fatorial(numero)

# Saída
print(f"O fatorial de {numero} é {resultado}")
