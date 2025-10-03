'''Receba 3 coeficientes A, B, C de uma equação do Segundo grau da fórmula AX²+BX+C=0.
Verifique e mostre a existência de raízes reais se caso exista, calcule e mostre'''

# Declaração variáveis
valorA = float(input("Insira o valor de A: "))
valorB = float(input("Insira o valor de B: "))
valorC = float(input("Insira o valor de C: "))

#Calular Delta.
Delta = (valorB**2)-(4*valorA*valorC)

#Valor das Raizes Caso Delta >= 0.
if Delta <0:
    print("Não existe raizes reais que satisfaçam essa operação")
else:
    
    raiz1 = (-1*valorB-Delta**0.5)/(2*valorA)
    raiz2 = (-1*valorB+Delta**0.5)/(2*valorA)
    print(f"Os valores de X são: {raiz1:.2f} e {raiz2:.2f}")