'''
Receba um número. Calcule e mostre os resultados da tabuada desse número.
'''

# Função que calcula e mostra a tabuada
def calcular_tabuada(numero):
    # tabuada
    for i in range(1, 11):
        resultado = numero * i
        print(f"{numero} x {i} = {resultado}")

# Declaração Variáveis
numero = int(input("Digite um número inteiro: "))

# Chamada da função
calcular_tabuada(numero)
