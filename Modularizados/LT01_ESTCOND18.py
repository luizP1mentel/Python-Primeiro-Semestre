'''
Questão:
Receba dois valores inteiros. Calcule e mostre o resultado da diferença pelo maior valor.
'''

# Procedimento para calcular diferença
def calcular_diferenca():
    valor1 = int(input("Insira o valor um: "))
    valor2 = int(input("Insira o valor dois: "))

    if valor1 > valor2:
        diferenca = valor1 - valor2
        print(f"A diferença dos valores {valor1} e {valor2} será: {diferenca}")
    elif valor1 < valor2:
        diferenca = valor2 - valor1
        print(f"A diferença dos valores {valor1} e {valor2} será: {diferenca}")
    else:
        print("Não possui diferença entre os valores")

# Chamada do procedimento
calcular_diferenca()
