'''Receba dois valores inteiros. Calcule e mostre o resultado da
diferença pelo maior valor'''

# Declaração variáveis
valor1 = int(input("Insira o valor um: "))
valor2 = int(input("Insira o valor dois: "))

# Estrutura sequencial para achar diferença entre valores
if valor1 > valor2:
    diferenca = valor1 - valor2
    print(f"A diferença dos valor {valor1} e {valor2} será: {diferenca}")
elif valor1 < valor2:
    diferenca = valor2 - valor1
    print(f"A diferença dos valor {valor1} e {valor2} será: {diferenca}")
else:
    print("Não possui diferença entre os valores")