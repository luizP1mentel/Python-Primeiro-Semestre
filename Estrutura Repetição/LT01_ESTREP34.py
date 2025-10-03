'''Receba um número. Calcule e mostre os resultados da tabuada desse número.'''
# Declaração Variáveis
numero = int(input("Digite um número inteiro: "))

# tabuada
for i in range(1, 11):
    resultado = numero * i
    print(f"{numero} x {i} = {resultado}")
