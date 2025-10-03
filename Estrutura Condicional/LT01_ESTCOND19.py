'''Receba 2 valores reais e calcule e mostre o maior deles.'''

# Declaração variáveis
valor1 = float(input(f"Insira o primeiro valor: "))
valor2 = float(input(f"Insira o segundo valor: "))

# Processamento
if valor1 > valor2:
    print(f"O maior valor é {valor1}")
elif valor1 < valor2:
    print(f"O maior valor é {valor2}")
else:
    print("Ambos os números são iguais")