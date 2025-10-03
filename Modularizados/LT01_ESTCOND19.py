'''
Questão:
Receba 2 valores reais e calcule e mostre o maior deles.
'''

# Procedimento para mostrar o maior valor
def mostrar_maior_valor():
    valor1 = float(input("Insira o primeiro valor: "))
    valor2 = float(input("Insira o segundo valor: "))

    if valor1 > valor2:
        print(f"O maior valor é {valor1}")
    elif valor1 < valor2:
        print(f"O maior valor é {valor2}")
    else:
        print("Ambos os números são iguais")

# Chamada do procedimento
mostrar_maior_valor()
