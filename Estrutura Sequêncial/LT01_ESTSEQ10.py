'''Receba 2 números reais. Calcule e mostre a diferença desses valores.'''

# Declaração variáveis
num1 = float(input("Insira o primeiro valor: "))
num2 = float(input("Insira o segundo valor: "))

# Cálculo de diferença
dif = ((num1 - num2)**2) ** 0.5

# Exibir resultado
print(f"A diferença entre {num1:.2f} e {num2:.2f} é {dif:.2f}")