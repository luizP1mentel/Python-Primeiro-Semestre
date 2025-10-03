'''
Calcule e mostre o quadrado dos números entre 10 e 150.
'''

# Função que calcula e mostra os quadrados
def calcular_quadrados():
    # Calcula e mostra o quadrado dos números entre 10 e 150
    for numero in range(10, 151):
        quadrado = numero ** 2
        print(f"O quadrado de {numero} é {quadrado}")

# Chamada da função
calcular_quadrados()
