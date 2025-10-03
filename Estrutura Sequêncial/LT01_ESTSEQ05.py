'''Receba os coeficientes A, B e C de uma equação do 2º grau
(AX²+BX+C=0). Calcule e mostre as raízes reais (considerar que a equação
possue 2 raízes).'''
# Declaração de variáveis
valorA = float(input("Insira o valor de A: "))
valorB = float(input("Insira o valor de B: "))
valorC = float(input("Insira o valor de C: "))

# Calcular Delta.
Delta = (valorB**2)-(4*valorA*valorC)

# Raizes
raiz1 = (-1*valorB-Delta**0.5)/(2*valorA)
raiz2 = (-1*valorB+Delta**0.5)/(2*valorA)

# Exibir Resultado
print(f"O valor das Raízes são: {raiz1} e {raiz2}")